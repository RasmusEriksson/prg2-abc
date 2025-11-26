Planen med detta projekt var att skapa ett inventory system som man kunde ha påsar innuti som i sig var sitt egna inventory.


Min plan för att detta skulle fungera var att göra inventory i sig en klass som skulle ha klassen item som sin bas, alltså att den kan existera som ett item inom ett inventory då det är item's fulla funktion.

Med det så gjorde jag att det som visas baseras på vilket inventory som är aktivt, så att om man skulle ändra något om vad inventory't så skulle det kunna visas genom att helt enkelt köra om samma funktion som skapade den till en början.

Genom att ha detta så kunde jag helt enkelt göra så att när man trycker på en "bag" i ett inventory så blir det nya aktiva inventory det som man just tryckte på.
För att också göra det så att man gå tillbaka så gav jag varje inventory en "parent" som då hänvisar till det inventory som inventory't finns i. Då med samma metod kan man gå tillbaka ett steg upp i "trädet" av inventories genom att hänvisa till föräldern istället.


Själva systemet för positionerna är helt enkelt en matris som använder sig av dictionary värden med x och y (även om den troligen skulle fungera lika bra som listor, använde dicts för att till en början så var allt inom terminalen och därför så ville jag hellre ha till exempel att det finns raden: (1-5) istället för: (0-4))