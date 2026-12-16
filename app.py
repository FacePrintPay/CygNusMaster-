from fastapi import FastAPI
app=FastAPI(title='CygNusMaster-')
@app.get('/api/health')
def h(): return {'status':'ok','node':'CygNusMaster-'}
