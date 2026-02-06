from fastapi import FastAPI, HTTPException
import httpx
from pydantic import BaseModel
from typing import Optional, List, Any

app = FastAPI(
    title="Pokémon API Wrapper",
    description="Una API simple que consume PokeAPI para obtener datos de Pokémon."
)

# Modelo de respuesta (simplificado)
class PokemonResponse(BaseModel):
    id: int
    name: str
    height: int
    weight: int
    types: List[str]
    abilities: List[str]
    base_experience: int

POKEAPI_BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

@app.get("/pokemon/{name_or_id}", response_model=PokemonResponse)
async def get_pokemon(name_or_id: str):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{POKEAPI_BASE_URL}{name_or_id.lower()}")
            response.raise_for_status()
            data = response.json()
        except httpx.HTTPStatusError:
            raise HTTPException(status_code=404, detail="Pokémon no encontrado")

    # Extraer los datos relevantes
    pokemon = PokemonResponse(
        id=data["id"],
        name=data["name"],
        height=data["height"],
        weight=data["weight"],
        types=[t["type"]["name"] for t in data["types"]],
        abilities=[a["ability"]["name"] for a in data["abilities"]],
        base_experience=data["base_experience"]
    )
    return pokemon

# Endpoint raíz opcional
@app.get("/")
async def root():
    return {"message": "¡Bienvenido a la API de Pokémon! Usa /pokemon/{nombre} para buscar."}