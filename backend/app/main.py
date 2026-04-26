from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.routes import router

app = FastAPI(title="Smart Fitness Planner API")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    errors = exc.errors()
    # Get the first error message and make it more user friendly
    err = errors[0]
    field = err['loc'][-1].capitalize()
    msg = err['msg']
    return JSONResponse(
        status_code=422,
        content={"detail": f"Invalid {field}: {msg}"},
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)