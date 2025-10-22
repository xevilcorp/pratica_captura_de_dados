# PRÁTICA - CAPTURA DE DADOS

Script em Python para captura de dados de processos judiciais do sistema Eproc do TJMG.

O script faz a busca dos seguintes nomes no formulário do site:
- "ADILSON DA SILVA"
- "JOAO DA SILVA MORAES"
- "RICARDO DE JESUS"
- "SERGIO FIRMINO DA SILVA"
- "HELENA FARIAS DE LIMA"
- "PAULO SALIM MALUF"
- "PEDRO DE SÁ"

## Instalação
### Pré-requisitos

    Python 3.8+

```bash
pip install requests beautifulsoup4
```

### Resultados
Ao executar o script após alguns segundos de processamento um arquivo resultados.json é gerado contendo essa estrutura:
```json
[
    {
    "searchName": "",
    "results": [
        {
        "id": "",
        "name": "",
        "cases": [
            {
            "processNumber": "",
            "author": "",
            "defendant": "",
            "situation": "",
            "judgingAuthority": "",
            "judge": "",
            "classAction": "",
            "details": {
                "Valor da Causa": "",
                ...
                }
            }
            ...
        ]
        },
    ]
    } 
    ...
]
```