import pandas as pd

def prepara_json(dataframe_a, dataframe_b):
    colunas_em_comum = [
        "NU_ANO_CENSO",
        "NO_REGIAO",
        "CO_REGIAO",
        "NO_UF",
        "SG_UF",
        "CO_UF",
        "NO_MUNICIPIO",
        "CO_MUNICIPIO",
        "NO_REGIAO_GEOG_INTERM",
        "NO_REGIAO_GEOG_IMED",
        "NO_DISTRITO",
        "NO_SUBDISTRITO",
        "NO_ENTIDADE",
        "CO_ENTIDADE",
        "CO_REDE",
        "TP_DEPENDENCIA",
        "TP_CATEGORIA_ESCOLA_PRIVADA",
        "TP_LOCALIZACAO",
        "TP_LOCALIZACAO_DIFERENCIADA",
        "IN_PODER_PUBLICO_PARCERIA",
        "TP_PODER_PUBLICO_PARCERIA",
    ]

    tabelao = pd.merge(dataframe_a, dataframe_b, on=colunas_em_comum, how="left")

    colunas_censo = [
        "NO_ENTIDADE",
        "CO_ENTIDADE",
        "NO_UF",
        "SG_UF",
        "CO_UF",
        "NO_MUNICIPIO",
        "CO_MUNICIPIO",
        "NU_ANO_CENSO",
        "QT_MAT_BAS",
    ]

    dataframe_filtrado_censo = tabelao[colunas_censo].copy()

    dataframe_filtrado_censo["QT_MAT_BAS"] = pd.to_numeric(
        dataframe_filtrado_censo["QT_MAT_BAS"], errors="coerce"
    )

    colunas_num = dataframe_filtrado_censo.select_dtypes(include="number").columns
    colunas_str = dataframe_filtrado_censo.select_dtypes(
        include=["string", "object"]
    ).columns

    dataframe_filtrado_censo[colunas_num] = dataframe_filtrado_censo[
        colunas_num
    ].fillna(0.0)
    dataframe_filtrado_censo[colunas_str] = dataframe_filtrado_censo[
        colunas_str
    ].fillna("")

    dataframe_filtrado_censo.insert(
        0, "id", (dataframe_filtrado_censo.index + 1).astype(str)
    )

    dataframe_filtrado_censo.to_json(
        "CensoEscolar.json",
        orient="records",
        force_ascii=False,
        indent=2,
    )


escolas = pd.read_csv(
    "TabelaEscola.csv", sep=";", encoding="latin-1", low_memory=False
)
matriculas = pd.read_csv(
    "TabelaMatricula.csv", sep=";", encoding="latin-1", low_memory=False
)

prepara_json(escolas, matriculas)