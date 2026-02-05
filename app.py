from fastapi import FastAPI
from rdkit import Chem
from rdkit.Chem import Descriptors

app = FastAPI()

@app.get("/assess")
def assess(smiles: str):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return {"error": "Invalid SMILES"}
    return {
        "MW": Descriptors.MolWt(mol),
        "LogP": Descriptors.MolLogP(mol)
    }

