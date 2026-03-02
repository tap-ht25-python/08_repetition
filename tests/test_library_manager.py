
# U01
# Som en användare
# vill jag kunna söka efter böcker baserat på titel
# så att jag vet om biblioteket har boken inne.

# Vi bestämmer att: Det ska finnas en sökfunktion i LibraryManager, som ska testas

# Acceptanskriterier för user story U01?
# AK1 när jag söker efter en boktitel som matchar minst en befintlig bok, ska funktionen returnera en lista med alla matchande bok-objekt
# AK2 när jag söker efter en boktitel som inte matchar någon befintlig bok, ska funktionen returnera en tom lista

def test__search_existing_book__returns_list():
    # Arrange
    library = LibraryManager()
    # expect - en icke-tom lista

    # Act
    result = library.search("liftarens guide")

    # Assert
    assert len(result) > 0
