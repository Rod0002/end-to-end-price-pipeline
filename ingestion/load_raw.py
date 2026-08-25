import os
import io

import pandas as pd
import psycopg2
from dotenv import load_dotenv


load_dotenv()


CSV_PATH = "data/Preços semestrais - AUTOMOTIVOS_2026.01.csv"
FILE_NAME = os.path.basename(CSV_PATH)


# =========================
# 1. Leitura do CSV
# =========================

df = pd.read_csv(
    CSV_PATH,
    sep=";"
)

print(f"Registros carregados: {len(df)}")


# =========================
# 2. Conexão com PostgreSQL
# =========================

connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

print("Conectado ao PostgreSQL!")

cursor = connection.cursor()


# =========================
# 3. Verificar idempotência
# =========================

cursor.execute(
    """
    SELECT 1
    FROM raw.ingestion_log
    WHERE file_name = %s
    """,
    (FILE_NAME,)
)

if cursor.fetchone():
    print(f"Arquivo já processado: {FILE_NAME}")

    cursor.close()
    connection.close()

    exit()


# =========================
# 4. Preparar dados
# =========================

buffer = io.StringIO()

df.to_csv(
    buffer,
    index=False,
    header=False,
    sep="\t",
    na_rep="\\N"
)

buffer.seek(0)


# =========================
# 5. Inserir na Bronze
# =========================

copy_sql = """
    COPY raw.combustiveis FROM STDIN WITH (
        FORMAT csv,
        DELIMITER E'\t',
        NULL '\\N'
    )
"""

cursor.copy_expert(copy_sql, buffer)


# =========================
# 6. Registrar ingestão
# =========================

cursor.execute(
    """
    INSERT INTO raw.ingestion_log
        (file_name, records_loaded)
    VALUES
        (%s, %s)
    """,
    (FILE_NAME, len(df))
)


# =========================
# 7. Commit
# =========================

connection.commit()

cursor.close()
connection.close()


print(
    f"{len(df)} registros inseridos na tabela "
    f"raw.combustiveis!"
)