# RDKit Cheminformatics API to Determine the Molecular Weight and LogP Values
This API takes the SMILES string representation of an organic molecule, and using RDKit, obtains their mol objects from their SMILES representation, using MolFromSmiles. 
The LogP and Molecular Weight are one of the few decriptors available on RDKit using Chem.Descriptors.
See https://www.rdkit.org/docs/source/rdkit.Chem.Descriptors.html for more details. 

# Instructions for Execution.
1. Clone the repository. 
2. Install all the dependencies available on requirements.txt.
3. On terminal, run the API using uvicorn app:app --reload
4. Test it out on your browser. For example, for ethanol (CH3CH2OH), the SMILES string is CCO.
http://127.0.0.1:8000/assess?smiles=CCO 

# List of End points 
GET /assess?smiles={SMILES_of_molecule}
SMILES_of_molecule = Simplified Molecular Input Line Entry System (SMILES) is a textual way to represent chemical structures, using a compact string of characters. SMILES string can be obtained using softwares like ChemDraw and Avogadro. 