# AI Resume Screener

Resume vs JD matching: skill extraction, coverage score, missing skills, suggestions. Real use: ATS-style screening before applying.

## Architecture
```
User -> Streamlit app.py -> screener_core.py (tested core logic) -> result/charts/score
```

## Setup
```bash
pip install -r requirements.txt
streamlit run app.py
python tests/test_project.py
```
Deploy free on Streamlit Cloud: connect repo, main file app.py.

## Limitations
Demo data realistic but synthetic; swap real dataset same schema. Add auth/DB/monitoring for production.

## Interview pitch
I built an ATS-style screener extracting skills, TF cosine similarity resume vs JD, explainable match score and missing-skill suggestions.

## Author
Aryan, B.Tech CSE (AI/ML) MRIIRS, github.com/aryanatomic
