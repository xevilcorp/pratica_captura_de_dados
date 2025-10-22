import requests
from bs4 import BeautifulSoup
from urllib.parse import parse_qs, urlparse
import json

def searchPeopleByName(searchName):
    url = "https://eproc-consulta-publica-1g.tjmg.jus.br/eproc/externo_controlador.php?acao=processo_consulta_publica"

    payload = {
        "txtStrParte": searchName,
        "chkFonetica": "S"
    }
    response = requests.post(url, data=payload)

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.select("tr")[1:]

    results = []
    for row in rows:
        linkElement = row.find("a")
        if not linkElement: continue
        name = linkElement.text.strip()
        href = linkElement.get("href")
        query = parse_qs(urlparse(href).query)
        results.append({"id": query.get("id_pessoa", [None])[0],"name": name})
    return results

def getCaseDetailFromProcessNumber(processNumber):
    url = "https://eproc-consulta-publica-1g.tjmg.jus.br/eproc/externo_controlador.php?acao=processo_seleciona_publica&acao_origem=processo_consulta_nome_parte_publica&acao_retorno=processo_consulta_nome_parte_publica&num_processo="
    response = requests.get(url + processNumber)
    soup = BeautifulSoup(response.text, "html.parser")
    detail = {}
    detail["situation"] = soup.select_one("#lblSituacao + span").text.strip()
    detail["judgingAuthority"] = soup.select_one("#lblOrgaoJulgador + span").text.strip()
    detail["judge"] = soup.select_one("#lblMagistrado + span").text.strip()
    detail["classAction"] = soup.select_one("#lblClasse + span").text.strip()
    detail["details"] = {}

    infoRows = soup.select("#fldInformacoesAdicionais td")
    lastInfoIsTitle = False
    lastInfo = ""
    for infoRow in infoRows:
        label = infoRow.select_one("label")
        if not label: continue
        labelText = label.text.strip().rstrip(":")
        if lastInfoIsTitle:
            detail["details"][lastInfo] = labelText
        else:
            lastInfo = labelText
        lastInfoIsTitle = not lastInfoIsTitle
    
    return detail
def getCasesFromPersonId(personId):
    base_url = "https://eproc-consulta-publica-1g.tjmg.jus.br/eproc/externo_controlador.php?acao=processo_consulta_nome_parte_publica&acao_origem=&acao_retorno=processo_consulta_publica&id_pessoa=" 
    response = requests.get(base_url + personId)

    soup = BeautifulSoup(response.text, "html.parser")

    rows = soup.select("#frmProcessoLista tr")[1:]
    cases = []
    for row in rows:
        cols = row.find_all("td")

        num_proc = cols[0].get_text(strip=True)
        autor = cols[1].get_text(strip=True)
        reu = cols[2].get_text(strip=True)
        
        cases.append({
            "processNumber": num_proc,
            "author": autor,
            "defendant": reu
        })
    return cases

inputNames = ["ADILSON DA SILVA", 
              "JOAO DA SILVA MORAES",
              "RICARDO DE JESUS",
              "SERGIO FIRMINO DA SILVA",
              "HELENA FARIAS DE LIMA",
              "PAULO SALIM MALUF",
              "PEDRO DE SÁ"]

outputJson = []
for name in inputNames:
    print("Procurando por:", name)
    people = searchPeopleByName(name)
    print("   Encontrado(s):", len(people))
    for person in people:
        print("   Buscando casos de:", person["name"])
        person["cases"] = getCasesFromPersonId(person["id"])
        print("      Casos encontrados:", len(person["cases"]))
        for case in person["cases"]:
            print("         Buscando detalhes do caso:", case["processNumber"])
            caseDetail = getCaseDetailFromProcessNumber(case["processNumber"])
            case.update(caseDetail)

    outputJson.append({
        "searchName": name,
        "results": people
    })

print("Salvando resultados em resultados.json")
with open("resultados.json", "w", encoding="utf-8") as f:
    json.dump(outputJson, f, ensure_ascii=False, indent=4)