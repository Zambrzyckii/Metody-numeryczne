"""Odczyt z archiwum NumPy NPZ gotowego równania macierzowego, które opisuje
problem elektromagnetyczny.

Przykład uruchamiany z katalogu pro2_src::

    from EM import read_EM_data
    A, b = read_EM_data()
    print(A.shape, A.nnz, b.shape)

A pozostaje rzadką macierzą CSC, a b ma kształt (n,).
Moduł odczytuje i sprawdza dane, lecz nie rozwiązuje układu.
"""

from hashlib import file_digest
from os import PathLike
from pathlib import Path
from typing import Any
from zipfile import BadZipFile

import numpy as np
from scipy.sparse import csc_matrix

DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "001" / "data4pro2.npz"
FORMAT_VERSION = 1


def read_EM_data(
    path: str | PathLike[str] | None = None,
) -> tuple[csc_matrix, np.ndarray]:
    """Zwróć (A, b) z pliku NPZ zgodnego ze schematem danych EM.

    Parametr path przyjmuje str lub pathlib.Path. Pominięcie go wybiera
    dołączony zbiór 001 niezależnie od bieżącego katalogu roboczego.
    Odczyt zachowuje precyzję i części urojone, bez zagęszczania A.
    Nieprawidłowy format lub wymiary powodują ValueError.
    Wymagane biblioteki: NumPy i SciPy. Odczyt nie wymaga MATLAB-a.
    """
    A, b, _ = _read_npz(path)
    return A, b


def _read_npz(
    path: str | PathLike[str] | None,
) -> tuple[csc_matrix, np.ndarray, dict[str, Any]]:
    try:
        return _read_npz_archive(path)
    except BadZipFile as exc:
        raise ValueError(
            "Archiwum NPZ jest uszkodzone lub ma nieprawidłową strukturę ZIP."
        ) from exc


def _read_npz_archive(
    path: str | PathLike[str] | None,
) -> tuple[csc_matrix, np.ndarray, dict[str, Any]]:
    """Wspólny odczyt tablic i ich pochodzenia dla obu publicznych funkcji."""
    path = (DEFAULT_DATA_PATH if path is None else Path(path)).resolve()
    required = {
        "format_version",
        "format",
        "shape",
        "data",
        "indices",
        "indptr",
        "b",
    }
    source_rhs_name = None
    with path.open("rb") as stream:
        loaded = np.load(stream, allow_pickle=False)
        if not isinstance(loaded, np.lib.npyio.NpzFile):
            raise ValueError(
                "Dane EM muszą być archiwum NPZ, nie pojedynczą tablicą NPY."
            )
        with loaded as archive:
            missing = required.difference(archive.files)
            if missing:
                raise ValueError(
                    f"Brak pól w pliku NPZ: {', '.join(sorted(missing))}"
                )
            if len(archive.files) != len(set(archive.files)):
                raise ValueError("Archiwum NPZ zawiera powtórzone nazwy pól.")
            version = archive["format_version"]
            storage = archive["format"]
            if (
                version.shape != ()
                or version.dtype.kind not in "iu"
                or version.item() != FORMAT_VERSION
            ):
                raise ValueError("Nieobsługiwana wersja formatu danych EM.")
            if (
                storage.shape != ()
                or storage.dtype.kind not in "SU"
                or storage.item() not in (b"csc", "csc")
            ):
                raise ValueError("Macierz A musi być zapisana w formacie CSC.")
            shape = archive["shape"]
            data = archive["data"]
            indices = archive["indices"]
            indptr = archive["indptr"]
            b = archive["b"]
            if "source_rhs_name" in archive.files:
                rhs_name = archive["source_rhs_name"]
                if rhs_name.shape != () or rhs_name.dtype.kind not in "SU":
                    raise ValueError(
                        "Nazwa źródłowej prawej strony musi być pojedynczym"
                        " napisem."
                    )
                source_rhs_name = rhs_name.item()
                if isinstance(source_rhs_name, bytes):
                    source_rhs_name = source_rhs_name.decode("utf-8")
        # Suma kontrolna dotyczy tego samego otwartego pliku co odczyt danych.
        stream.seek(0)
        checksum = file_digest(stream, "sha256").hexdigest()

    if (
        shape.shape != (2,)
        or shape.dtype.kind not in "iu"
        or shape[0] <= 0
        or shape[0] != shape[1]
    ):
        raise ValueError("Macierz A musi być niepusta i kwadratowa.")
    n = int(shape[0])
    if data.ndim != 1 or data.dtype.kind not in "fciub":
        raise ValueError(
            "Wartości A muszą być jednowymiarową tablicą liczbową."
        )
    if (
        indices.ndim != 1
        or indices.dtype.kind not in "iu"
        or indptr.ndim != 1
        or indptr.dtype.kind not in "iu"
    ):
        raise ValueError(
            "Indeksy CSC muszą być jednowymiarowymi tablicami całkowitymi."
        )
    if (
        len(indices) != len(data)
        or len(indptr) != n + 1
        or indptr[0] != 0
        or indptr[-1] != len(data)
        or np.any(indptr[1:] < indptr[:-1])
        or np.any(indices < 0)
        or np.any(indices >= n)
    ):
        raise ValueError("Nieprawidłowa struktura indeksów CSC.")
    if b.shape != (n,) or b.dtype.kind not in "fciub":
        raise ValueError("Wektor b musi być tablicą liczbową o kształcie (n,).")
    if not np.all(np.isfinite(data)) or not np.all(np.isfinite(b)):
        raise ValueError("A i b muszą zawierać wyłącznie skończone wartości.")

    A = csc_matrix((data, indices, indptr), shape=(n, n))
    A.check_format(full_check=True)
    provenance = {
        "source": str(path),
        "sha256": checksum,
        "format_version": FORMAT_VERSION,
        "source_rhs_name": source_rhs_name,
    }
    return A, b, provenance
