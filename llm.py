import os, json, urllib.request

def available():
    return bool(os.getenv("LLM_API_KEY") and os.getenv("LLM_MODEL"))

def ask(system, user):
    if not available(): raise RuntimeError("Set LLM_API_KEY and LLM_MODEL in the server environment.")
    base=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    data=json.dumps({"model":os.environ["LLM_MODEL"],"messages":[{"role":"system","content":system},{"role":"user","content":user}],"temperature":0}).encode()
    req=urllib.request.Request(base+"/chat/completions",data=data,headers={"Authorization":"Bearer "+os.environ["LLM_API_KEY"],"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=45) as response: result=json.load(response)
    return result["choices"][0]["message"]["content"]
