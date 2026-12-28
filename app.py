TITLE="QueryPilot"

from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel, Field
import os, hmac
app=FastAPI(title=TITLE,version='2.0')
ROOT=Path(__file__).parent
@app.get('/',include_in_schema=False)
def home():return FileResponse(ROOT/'static/index.html')
@app.get('/health')
def health():return {'status':'ok','version':'2.0'}
app.mount('/static',StaticFiles(directory=ROOT/'static'),name='static')
def require_token(request, name):
    token=os.getenv(name,'')
    if not token or not hmac.compare_digest(token,request.headers.get('X-Access-Token','')):raise HTTPException(403,'Server access token is required.')

from llm import available,ask
@app.get('/api/config')
def config():return {'llm':bool(available() and os.getenv('LLM_ACCESS_TOKEN'))}


from core import SCHEMA,PRESETS,run
import time
class Query(BaseModel):sql:str=Field(min_length=1,max_length=4000)
class Question(BaseModel):question:str=Field(min_length=1,max_length=1500)
@app.get('/api/catalog')
def catalog():return {'schema':SCHEMA,'presets':PRESETS,'rows':240}
@app.post('/api/query')
def query(data:Query):
    t=time.monotonic()
    try:cols,rows=run(data.sql)
    except Exception:raise HTTPException(400,'Query rejected. Use a valid read-only SELECT against sales.')
    return dict(columns=cols,rows=rows[:500],truncated=len(rows)>500,elapsed_ms=round((time.monotonic()-t)*1000))
@app.post('/api/generate')
def generate(data:Question,request:Request):
    require_token(request,'LLM_ACCESS_TOKEN')
    try:return {'sql':ask('Return one SQLite SELECT statement only, no markdown. Schema: '+SCHEMA,data.question).strip().removeprefix(chr(96)*3+'sql').removesuffix(chr(96)*3).strip()}
    except Exception:raise HTTPException(502,'Model request failed.')
