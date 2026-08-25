select
    regiao_sigla,
    estado_sigla,
    municipio,
    revenda,
    cnpj_revenda,
    nome_rua,
    numero_rua,
    complemento,
    bairro,
    cep,
    produto,
    data_coleta,
    valor_venda,
    valor_compra,
    unidade_medida,
    bandeira

from {{ source('raw', 'combustiveis') }}