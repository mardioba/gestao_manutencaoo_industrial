import pandas as pd
import sys
import os

# Adiciona a raiz do projeto ao path para importar pacotes
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal, Base, engine
from app.models.asset import Asset
from app.models.technician import Technician
from app.models.material import Material

def import_data(csv_path: str):
    print(f"Lendo arquivo CSV: {csv_path}")
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"Erro ao ler CSV: {e}")
        return

    # Garante que as tabelas existam
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        print("Importando Ativos...")
        assets_df = df[df['tipo'] == 'ativo']
        for _, row in assets_df.iterrows():
            asset = Asset(
                tag=row['codigo'],
                name=row['nome'],
                cost_center=row.get('centro_custo', None)
            )
            # Verifica se ja existe
            if not db.query(Asset).filter(Asset.tag == asset.tag).first():
                db.add(asset)
                
        print("Importando Técnicos...")
        techs_df = df[df['tipo'] == 'tecnico']
        for _, row in techs_df.iterrows():
            tech = Technician(
                name=row['nome'],
                specialty=row.get('especialidade', None),
                hourly_rate=float(row.get('valor', 0.0))
            )
            if not db.query(Technician).filter(Technician.name == tech.name).first():
                db.add(tech)
                
        print("Importando Materiais...")
        mats_df = df[df['tipo'] == 'material']
        for _, row in mats_df.iterrows():
            mat = Material(
                part_number=row['codigo'],
                name=row['nome'],
                unit_cost=float(row.get('valor', 0.0))
            )
            if not db.query(Material).filter(Material.part_number == mat.part_number).first():
                db.add(mat)
                
        db.commit()
        print("Importação concluída com sucesso.")
        
    except Exception as e:
        print(f"Erro durante a importação: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python import_csv.py <caminho_para_o_arquivo.csv>")
        sys.exit(1)
        
    import_data(sys.argv[1])
