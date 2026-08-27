select
    trim(regiao_sigla) as regiao_sigla,
    trim(estado_sigla) as estado_sigla,
    trim(municipio) as municipio,
    trim(revenda) as revenda,
    cnpj_revenda,
    trim(nome_rua) as nome_rua,
    numero_rua,
    complemento,
    trim(bairro) as bairro,
    cep,
    trim(produto) as produto,

    to_date(data_coleta, 'DD/MM/YYYY') as data_coleta,

    cast(replace(valor_venda, ',', '.') as numeric) as valor_venda,

    valor_compra,

    trim(unidade_medida) as unidade_medida,
    trim(bandeira) as bandeira

from {{ source('raw', 'combustiveis') }}