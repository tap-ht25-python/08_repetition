
class LibraryManager:
    """Representerar ett bibliotek
    böcker
    användare (personer som har lånekort)
    förmåga att söka efter böcker
    kunna låna böcker, lämna tillbaka

    def search() -> Book[]
    """

    def __init__(self, books):
        self.catalogue = books

    def search(self, title):
        # Obs! "in" är CASE SENSITIVE, använd regex i riktiga tillämpning
        results = list(filter(lambda book: title in book.title, self.catalogue))
        return results