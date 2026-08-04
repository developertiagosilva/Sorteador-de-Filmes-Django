import random
from django.shortcuts import render, redirect
from .models import Sorteio

dicionario = {
    1929: {"nome": "Wings", "diretor": "William A. Wellman"},
        1930: {"nome": "The Broadway Melody", "diretor": "Harry Beaumont"},
        1931: {"nome": "All Quiet on the Western Front", "diretor": "Lewis Milestone"},
        1932: {"nome": "Cimarron", "diretor": "Wesley Ruggles"},
        1933: {"nome": "Grand Hotel", "diretor": "Edmund Goulding"},
        1934: {"nome": "Cavalcade", "diretor": "Frank Lloyd"},
        1935: {"nome": "It Happened One Night", "diretor": "Frank Capra"},
        1936: {"nome": "The Informer", "diretor": "John Ford"},
        1937: {"nome": "The Great Ziegfeld", "diretor": "Robert Z. Leonard"},
        1938: {"nome": "The Life of Emile Zola", "diretor": "William Dieterle"},
        1939: {"nome": "You Can’t Take It with You", "diretor": "Frank Capra"},
        1940: {"nome": "Gone with the Wind", "diretor": "Victor Fleming"},
        1941: {"nome": "Rebecca", "diretor": "Alfred Hitchcock"},
        1942: {"nome": "How Green Was My Valley", "diretor": "John Ford"},
        1943: {"nome": "Mrs. Miniver", "diretor": "William Wyler"},
        1944: {"nome": "Casablanca", "diretor": "Michael Curtiz"},
        1945: {"nome": "Going My Way", "diretor": "Leo McCarey"},
        1946: {"nome": "The Lost Weekend", "diretor": "Billy Wilder"},
        1947: {"nome": "The Best Years of Our Lives", "diretor": "William Wyler"},
        1948: {"nome": "Gentleman’s Agreement", "diretor": "Elia Kazan"},
        1949: {"nome": "Hamlet", "diretor": "Laurence Olivier"},
        1950: {"nome": "All the King's Men", "diretor": "Robert Rossen"},
        1951: {"nome": "All About Eve", "diretor": "Joseph L. Mankiewicz"},
        1952: {"nome": "An American in Paris", "diretor": "Vincente Minnelli"},
        1953: {"nome": "The Greatest Show on Earth", "diretor": "Cecil B. DeMille"},
        1954: {"nome": "From Here to Eternity", "diretor": "Fred Zinnemann"},
        1955: {"nome": "On the Waterfront", "diretor": "Elia Kazan"},
        1956: {"nome": "Marty", "diretor": "Delbert Mann"},
        1957: {"nome": "Around the World in 80 Days", "diretor": "Michael Anderson"},
        1958: {"nome": "The Bridge on the River Kwai", "diretor": "David Lean"},
        1959: {"nome": "Gigi", "diretor": "Vincente Minnelli"},
        1960: {"nome": "Ben-Hur", "diretor": "William Wyler"},
        1961: {"nome": "The Apartment", "diretor": "Billy Wilder"},
        1962: {"nome": "West Side Story", "diretor": "Robert Wise"},
        1963: {"nome": "Lawrence of Arabia", "diretor": "David Lean"},
        1964: {"nome": "Tom Jones", "diretor": "Tony Richardson"},
        1965: {"nome": "My Fair Lady", "diretor": "George Cukor"},
        1966: {"nome": "The Sound of Music", "diretor": "Robert Wise"},
        1967: {"nome": "A Man for All Seasons", "diretor": "Fred Zinnemann"},
        1968: {"nome": "In the Heat of the Night", "diretor": "Norman Jewison"},
        1969: {"nome": "Oliver!", "diretor": "Carol Reed"},
        1970: {"nome": "Midnight Cowboy", "diretor": "John Schlesinger"},
        1971: {"nome": "Patton", "diretor": "Franklin J. Schaffner"},
        1972: {"nome": "The French Connection", "diretor": "William Friedkin"},
        1973: {"nome": "The Godfather", "diretor": "Francis Ford Coppola"},
        1974: {"nome": "The Sting", "diretor": "George Roy Hill"},
        1975: {"nome": "The Godfather Part II", "diretor": "Francis Ford Coppola"},
        1976: {"nome": "One Flew Over the Cuckoo's Nest", "diretor": "Miloš Forman"},
        1977: {"nome": "Rocky", "diretor": "John G. Avildsen"},
        1978: {"nome": "Annie Hall", "diretor": "Woody Allen"},
        1979: {"nome": "The Deer Hunter", "diretor": "Michael Cimino"},
        1980: {"nome": "Kramer vs. Kramer", "diretor": "Robert Benton"},
        1981: {"nome": "Ordinary People", "diretor": "Robert Redford"},
        1982: {"nome": "Chariots of Fire", "diretor": "Hugh Hudson"},
        1983: {"nome": "Gandhi", "diretor": "Richard Attenborough"},
        1984: {"nome": "Terms of Endearment", "diretor": "James L. Brooks"},
        1985: {"nome": "Amadeus", "diretor": "Miloš Forman"},
        1986: {"nome": "Out of Africa", "diretor": "Sydney Pollack"},
        1987: {"nome": "Platoon", "diretor": "Oliver Stone"},
        1988: {"nome": "The Last Emperor", "diretor": "Bernardo Bertolucci"},
        1989: {"nome": "Rain Man", "diretor": "Barry Levinson"},
        1990: {"nome": "Driving Miss Daisy", "diretor": "Bruce Beresford"},
        1991: {"nome": "Dances with Wolves", "diretor": "Kevin Costner"},
        1992: {"nome": "The Silence of the Lambs", "diretor": "Jonathan Demme"},
        1993: {"nome": "Unforgiven", "diretor": "Clint Eastwood"},
        1994: {"nome": "Schindler’s List", "diretor": "Steven Spielberg"},
        1995: {"nome": "Forrest Gump", "diretor": "Robert Zemeckis"},
        1996: {"nome": "Braveheart", "diretor": "Mel Gibson"},
        1997: {"nome": "The English Patient", "diretor": "Anthony Minghella"},
        1998: {"nome": "Titanic", "diretor": "James Cameron"},
        1999: {"nome": "Shakespeare in Love", "diretor": "John Madden"},
        2000: {"nome": "American Beauty", "diretor": "Sam Mendes"},
        2001: {"nome": "Gladiator", "diretor": "Ridley Scott"},
        2002: {"nome": "A Beautiful Mind", "diretor": "Ron Howard"},
        2003: {"nome": "Chicago", "diretor": "Rob Marshall"},
        2004: {
            "nome": "The Lord of the Rings: The Return of the King",
            "diretor": "Peter Jackson",
        },
        2005: {"nome": "Million Dollar Baby", "diretor": "Clint Eastwood"},
        2006: {"nome": "Crash", "diretor": "Paul Haggis"},
        2007: {"nome": "The Departed", "diretor": "Martin Scorsese"},
        2008: {"nome": "No Country for Old Men", "diretor": "Joel Coen e Ethan Coen"},
        2009: {"nome": "Slumdog Millionaire", "diretor": "Danny Boyle"},
        2010: {"nome": "The Hurt Locker", "diretor": "Kathryn Bigelow"},
        2011: {"nome": "The King's Speech", "diretor": "Tom Hooper"},
        2012: {"nome": "The Artist", "diretor": "Michel Hazanavicius"},
        2013: {"nome": "Argo", "diretor": "Ben Affleck"},
        2014: {"nome": "12 Years a Slave", "diretor": "Steve McQueen"},
        2015: {"nome": "Birdman", "diretor": "Alejandro G. Iñárritu"},
        2016: {"nome": "Spotlight", "diretor": "Tom McCarthy"},
        2017: {"nome": "Moonlight", "diretor": "Barry Jenkins"},
        2018: {"nome": "The Shape of Water", "diretor": "Guillermo del Toro"},
        2019: {"nome": "Green Book", "diretor": "Peter Farrelly"},
        2020: {"nome": "Parasite", "diretor": "Bong Joon Ho"},
        2021: {"nome": "Nomadland", "diretor": "Chloé Zhao"},
        2022: {"nome": "CODA", "diretor": "Sian Heder"},
        2023: {
            "nome": "Everything Everywhere All at Once",
            "diretor": "Daniel Kwan e Daniel Scheinert",
        },
        2024: {"nome": "Oppenheimer", "diretor": "Christopher Nolan"},
        2025: {"nome": "Anora", "diretor": "Sean Baker"},
}

def sorteio(request):
    if request.method == "POST":
        anos = list(dicionario.keys())
        ano_sorteado = random.choice(anos)
        filme = dicionario[ano_sorteado]

        Sorteio.objects.create(
            ano=ano_sorteado,
            nome=filme["nome"],
            diretor=filme["diretor"]
        )

        return redirect("historico")

    return render(request, "app/sorteio.html")

def historico(request):
    sorteios = Sorteio.objects.all().order_by("-id")
    return render(request, "app/historico.html", {"sorteios": sorteios})