# População
def get_city_country(city: str, country: str, population: int = 0):
    """Retorna um nome de cidade e seu país, elegantemente formatado"""
    if population != 0:
        city_country = f"{city}, {country} - Population {population}"
    else:
        city_country = f"{city}, {country}"

    return city_country.title()
