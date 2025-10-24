from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app= FastAPI()
template=Jinja2Templates(directory="template")
@app. get("/",response_class=HTMLResponse)
def getusers(request: Request):
    return template.TemplateResponse("index.html",
                                     {"request":request, "name":"Ijesha land"})



@app.post("/create-book", response_class=HTMLResponse)
def appBook(author):
    