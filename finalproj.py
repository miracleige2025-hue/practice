
import typer
import requests
import re
import json
from datetime import datetime
import csv

app = typer.Typer()

API_KEY = "1d2f804cb131a9af68b9021d77240a4b"
LIST_API_URL = "https://api.itjobs.pt/job/list.json"
#a
@app.command("top")
def listar_trabalhos_recentes(n: int = typer.Argument(..., help="Número de trabalhos a listar"),
                              csv_file: str = typer.Option(None, "--csv", help="Nome do ficheiro CSV para exportar")):
    
    
    
    url = f"{LIST_API_URL}?limit={n}&api_key={API_KEY}"
    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json, text/plain, */*",
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        trabalhos = response.json().get("results", [])

        if not trabalhos:
            typer.echo("Nenhum trabalho encontrado.")
            return
        
        trabalhos_filtrados = [
            {
                "job_id": t.get("id"),
                'titulo': t.get('title', 'N/A'),
                "job_type": t.get("types", [{}])[0].get("name"),
                "company_id": t.get("company", {}).get("id"),
                'empresa': t.get('company', {}).get('name', 'N/A'),
                'data_publicacao': t.get('publishedAt', 'N/A'),
                'salario': t.get('wage', 'N/A'),
                'localizacao':  t.get("locations", [{}])[0].get("name"),
                
            }

            for t in trabalhos
        ]

        if csv_file:
            exportar_csv(trabalhos, csv_file)
            typer.echo(f"Dados exportados para {csv_file}")
            return

        typer.echo(json.dumps(trabalhos_filtrados, indent=2, ensure_ascii=False))

    except requests.RequestException as erro:
        typer.echo(f"Erro ao aceder à API: {erro}", err=True)
