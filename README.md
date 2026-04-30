# BMI & Calorie Calculator — Django Project

Een Django-webapplicatie die op basis van persoonlijke gegevens de **Body Mass Index (BMI)** en de **dagelijkse caloriebehoefte** berekent. Dit project is uitgewerkt in het kader van de opdracht *Designing & Developing een Django Web Application* (Odisee, 2025-2026).

🔗 **Repository:** [https://github.com/Salah-91/my_health_club](https://github.com/Salah-91/my_health_club)

## Studenten

- **Salaheddine Sennouni**
- **Ilias Darkik**

## Beschrijving

De applicatie past twee wetenschappelijke formules toe in een socio-economische / gezondheidscontext:

1. **BMI-formule:** `BMI = gewicht (kg) / (lengte (m))²`
2. **Harris-Benedict formule** voor de berekening van het Basaal Metabolisme (BMR), vermenigvuldigd met een activiteitsfactor om de totale dagelijkse caloriebehoefte te bekomen.

### Inputs (5 variabelen)

- Gewicht (kg)
- Lengte (cm)
- Leeftijd (jaren)
- Geslacht (man / vrouw)
- Activiteitsniveau (weinig / licht / matig / actief / zeer actief)

### Outputs (3 resultaten)

- **BMI**-waarde
- **BMI-categorie** (Ondergewicht / Normaal gewicht / Overgewicht / Obesitas)
- **Dagelijkse caloriebehoefte** in kcal

## Technologieën

- **Python 3.13**
- **Django 6.0.3**
- **SQLite** (default database)
- **HTML5 + CSS** voor de template
- **PyCharm** als IDE

## Projectstructuur (MVT)

```
Opdracht Django 25-26/
│
├── my_health_club/          # Project configuratie
│   ├── settings.py          # DEBUG, ALLOWED_HOSTS, INSTALLED_APPS
│   ├── urls.py              # Hoofd URL-configuratie
│   ├── asgi.py
│   └── wsgi.py
│
├── health_app/              # De Django app
│   ├── models.py            # HealthRecord model
│   ├── views.py             # Logica + formules (View)
│   ├── urls.py              # App URL-routing
│   ├── apps.py
│   ├── migrations/
│   └── templates/
│       └── index.html       # User Interface (Template)
│
├── bmi_calc.py              # Originele Python script (test buiten Django)
├── manage.py                # Django CLI
└── db.sqlite3               # SQLite database
```

## Installatie & Gebruik

### 1. Clone de repository

```bash
git clone https://github.com/Salah-91/my_health_club.git
cd my_health_club
```

### 2. Maak een virtuele omgeving en activeer ze

```bash
python -m venv myworld
# Op Windows:
myworld\Scripts\activate
# Op macOS / Linux:
source myworld/bin/activate
```

### 3. Installeer Django

```bash
pip install django
```

### 4. Voer migraties uit

```bash
python manage.py migrate
```

### 5. Start de development server

```bash
python manage.py runserver
```

### 6. Open de applicatie

Ga in de browser naar: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Voorbeeldberekening

| Input | Waarde |
|---|---|
| Gewicht | 70 kg |
| Lengte | 168 cm |
| Leeftijd | 19 jaar |
| Geslacht | Man |
| Activiteit | Licht actief |

**Resultaat:**
- BMI: **24.8** → Normaal gewicht
- Dagelijkse caloriebehoefte: **2371 kcal**
