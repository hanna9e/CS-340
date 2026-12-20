# CS 340: Client/Server Development

Portfolio artifacts from Project Two, a dashboard for Grazioso Salvare that pulls Austin Animal Center outcome data from MongoDB and filters it down to dogs that are good candidates for rescue training.

## What's in this repo

- `ProjectTwoDashboard.ipynb`: the Dash dashboard (radio button filters, data table, breed pie chart, and map)
- `CRUD_Python_Module.py`: the `AnimalShelter` class from Project One that the dashboard uses to talk to MongoDB
- `Grazioso Salvare Logo.png`: logo used in the dashboard header
- `ProjectTwo_README.docx`: the full Project Two README with screenshots, tools used, and challenges

The database password in the notebook is replaced with a placeholder. To run it, put in the password for your own `aacuser` account.

## Reflection

### How do you write programs that are maintainable, readable, and adaptable?

For me it mostly comes down to keeping each piece responsible for one thing. The CRUD module from Project One is a good example. All the MongoDB code lives in the `AnimalShelter` class, and the username and password get passed in when the object is created instead of being hard-coded. When I got to Project Two, the dashboard didn't need to know anything about PyMongo. It just builds a query dictionary for whichever rescue type is selected and calls `db.read(query)`. If something broke in a query, I knew to look at the filter callback. If something broke with the connection, I knew to look at the module.

I also put guards in the module that saved me from my own mistakes, like refusing to update or delete with an empty query since `{}` matches the whole collection. Comments explain why something is there, not what the line does. The note about "Doberman Pinsch" is a good example, because without it the extra spelling in the query looks like a typo.

Going forward I could reuse the module for anything else that needs the shelter data, like a small Flask API, an intake form for adding new animals, or scripts that generate reports. The database and collection names are still hard-wired to `aac` and `animals`, so the next step to make it truly reusable would be passing those in the same way I pass in the login.

### How do you approach a problem as a computer scientist?

I started with the client's requirements and worked toward code in small pieces. The Dashboard Specifications Document had a table that mapped each rescue type to breeds, sex, and an age range in weeks, so I turned each row into a MongoDB query. The CRUD module, the data table, and the map were all built and tested in earlier milestones, so Project Two was mostly connecting them and adding the filters.

The biggest lesson was to check the actual data instead of trusting the spec. The Disaster filter wasn't returning any Dobermans because the spec said "Doberman Pinscher" and the data says "Doberman Pinsch." I only found that by searching the breed column directly. In CS 255 I wrote requirements and design documents for a fictional client, but nothing in that course ran against real data. Here the requirements had to turn into working queries, and the data didn't always match what the client described.

For future client databases, I'd look at the distinct values in the fields I plan to filter on before writing any queries, add indexes on those fields once the data gets large, and keep all the query logic in one place so a requirement change only touches one function. If something in the requirements is ambiguous, I'd rather ask the client early than guess.

### What do computer scientists do, and why does it matter?

A lot of it is taking data that already exists and making it useful to people who don't want to write queries. Grazioso Salvare's staff could technically get the same results by digging through a 10,000-row spreadsheet, but that's slow and it's easy to miss a dog that fits. With the dashboard they click one radio button and get a list that already matches their breed, sex, and age requirements. The pie chart shows the breed mix at a glance, and the map shows where an animal is. That means less time searching and more time training, and they're less likely to pass over a good candidate. It's not flashy work, but it directly affects how many dogs end up in rescue programs.
