# pylint: disable=import-outside-toplevel
# pylint: disable=line-too-long
# flake8: noqa
"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""


def pregunta_01():
    """
    La información requerida para este laboratio esta almacenada en el
    archivo "files/input.zip" ubicado en la carpeta raíz.
    Descomprima este archivo.

    Como resultado se creara la carpeta "input" en la raiz del
    repositorio, la cual contiene la siguiente estructura de archivos:


    ```
    train/
        negative/
            0000.txt
            0001.txt
            ...
        positive/
            0000.txt
            0001.txt
            ...
        neutral/
            0000.txt
            0001.txt
            ...
    test/
        negative/
            0000.txt
            0001.txt
            ...
        positive/
            0000.txt
            0001.txt
            ...
        neutral/
            0000.txt
            0001.txt
            ...
    ```

    A partir de esta informacion escriba el código que permita generar
    dos archivos llamados "train_dataset.csv" y "test_dataset.csv". Estos
    archivos deben estar ubicados en la carpeta "output" ubicada en la raiz
    del repositorio.

    Estos archivos deben tener la siguiente estructura:

    * phrase: Texto de la frase. hay una frase por cada archivo de texto.
    * sentiment: Sentimiento de la frase. Puede ser "positive", "negative"
      o "neutral". Este corresponde al nombre del directorio donde se
      encuentra ubicado el archivo.

    Cada archivo tendria una estructura similar a la siguiente:

    ```
    |    | phrase                                                                                                                                                                 | target   |
    |---:|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------|
    |  0 | Cardona slowed her vehicle , turned around and returned to the intersection , where she called 911                                                                     | neutral  |
    |  1 | Market data and analytics are derived from primary and secondary research                                                                                              | neutral  |
    |  2 | Exel is headquartered in Mantyharju in Finland                                                                                                                         | neutral  |
    |  3 | Both operating profit and net sales for the three-month period increased , respectively from EUR16 .0 m and EUR139m , as compared to the corresponding quarter in 2006 | positive |
    |  4 | Tampere Science Parks is a Finnish company that owns , leases and builds office properties and it specialises in facilities for technology-oriented businesses         | neutral  |
    ```


    """
    import os
    import zipfile
    from pathlib import Path

    import pandas as pd

    repo_root = Path(".")
    zip_path = repo_root / "files" / "input.zip"
    input_dir = repo_root / "files" / "input"
    output_dir = repo_root / "files" / "output"

    # Ensure input directory exists: if not, try to unzip files/input.zip
    if not input_dir.exists():
        if not zip_path.exists():
            raise FileNotFoundError(f"Expected '{zip_path}' or '{input_dir}' to exist")
        with zipfile.ZipFile(zip_path, "r") as zf:
            # Extract into files/ so that files/input/ is created
            zf.extractall(repo_root / "files")

    output_dir.mkdir(parents=True, exist_ok=True)

    for split in ("train", "test"):
        phrases = []
        targets = []

        split_dir = input_dir / split
        if not split_dir.exists():
            # If a split is missing, create an empty CSV
            df_empty = pd.DataFrame({"phrase": [], "target": []})
            df_empty.to_csv(output_dir / f"{split}_dataset.csv", index=False)
            continue

        # iterate sentiment directories (positive, negative, neutral)
        for sentiment_dir in sorted([p for p in split_dir.iterdir() if p.is_dir()]):
            sentiment = sentiment_dir.name
            # iterate files inside the sentiment directory
            for txt_file in sorted([p for p in sentiment_dir.iterdir() if p.is_file()]):
                try:
                    with txt_file.open("r", encoding="utf-8") as fh:
                        text = fh.read().strip()
                except UnicodeDecodeError:
                    # fallback to latin-1 if utf-8 fails
                    with txt_file.open("r", encoding="latin-1") as fh:
                        text = fh.read().strip()

                phrases.append(text)
                targets.append(sentiment)

        df = pd.DataFrame({"phrase": phrases, "target": targets})
        df.to_csv(output_dir / f"{split}_dataset.csv", index=False)

