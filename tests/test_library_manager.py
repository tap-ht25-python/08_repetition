from library_manager import LibraryManager
from book import Book

# U01
# Som en användare
# vill jag kunna söka efter böcker baserat på titel
# så att jag vet om biblioteket har boken inne.

# Vi bestämmer att: Det ska finnas en sökfunktion i LibraryManager, som ska testas

# Acceptanskriterier för user story U01?
# AK1 när jag söker efter en boktitel som matchar minst en befintlig bok, ska funktionen returnera en lista med alla matchande bok-objekt
# AK2 när jag söker efter en boktitel som inte matchar någon befintlig bok, ska funktionen returnera en tom lista


# testdata - några böcker
test_books = [
    Book("Liftarens guide till galaxen", "Douglas Adams"),
    Book("Momo eller kampen om tiden", "Michael Ende"),
    Book("Liftarens guide till skärgården", "Nisse Segel")
]


def test__search_existing_book__returns_list():
    # Arrange
    library = LibraryManager(test_books)
    # expect - en icke-tom lista

    # Act
    result = library.search("Liftarens guide")

    # Assert
    assert len(result) > 0


def test__search_non_existing_book__returns_empty_list():
    # Arrange
    library = LibraryManager(test_books)

    # Act
    result = library.search("Bamse")

    # Assert
    assert len(result) == 0


# Öva mera - skriv testfall som kontrollerar att result innehåller rätt antal objekt, och att varje bok-objekt faktiskt har en matchande titel

