# Grazioso Salvare | Animal Outcomes Explorer

Eddie Loya · CS 340 Client/Server Development

This dashboard helps Grazioso Salvare review Austin Animal Center records for potential search-and-rescue dogs. Choose a rescue type to narrow the table and update the breed chart. Select a row to see that animal’s recorded location on the map.

## Project Two

- [Dashboard notebook](ProjectTwoDashboard.ipynb)
- [Python CRUD module](CRUD_Python_Module.py)
- [Project Two README with setup instructions and screenshots](Eddie_Loya_CS340_ProjectTwo_README.docx)

Keep the notebook, Python module, and logo together. Follow the Word document to prepare the course MongoDB database and Python environment. In this portfolio copy, enter your MongoDB username and password when prompted in Jupyter. The password stays out of the saved notebook.

## Course reflection

### How do I keep programs readable and adaptable?

I like being able to tell where to look when something breaks. In Project One, I put the create, read, update, and delete operations in the AnimalShelter class. In Project Two, the dashboard could call read() with a different query for each rescue type without repeating the connection code in every callback. That also gave me one place to check when the database connection failed. I could reuse the same module in a shelter intake tool that lets staff add records and correct information.

### How do I approach a client’s problem?

I started with a question a trainer might ask. Which dogs should I look at first for water rescue? I translated the breed, age, and sex requirements into a MongoDB query, then used the results to drive the table and chart. Compared with earlier assignments where I could test one function at a time, I had to follow a selection all the way from the database to the map.

One issue made that lesson stick. A failed login left me with an empty table, and the error I saw was about a missing _id column. I corrected the credentials and added checks for empty results. On a future project, I would review sample records with the client, agree on expected matches, and test a failed connection separately from a valid search that finds no matches.

### Why does this work matter?

Computer scientists turn the decisions people make at work into tools they can use and check. A trainer can switch from water rescue to mountain rescue without manually comparing every shelter record against a second set of criteria. The chart gives a quick picture of the available breeds, and the table lets the trainer inspect individual dogs. The dashboard helps build a shortlist. The trainer still decides which dogs are ready for an evaluation.
