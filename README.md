# CS 340: Grazioso Salvare Rescue Dog Dashboard

Made by Amin for CS 340 at SNHU.

## What's in This Repository

- **ProjectTwoDashboard.ipynb**: the dashboard code (built with Dash, runs in Jupyter Lab)
- **CRUD_Python_Module.py**: the CRUD Python module from Project One that the dashboard uses to talk to MongoDB
- **Grazioso Salvare Logo.png**: the logo shown on the dashboard
- **ProjectTwo_README.docx**: the full Project Two README, with screenshots and steps to run the project

## About the Project

Grazioso Salvare trains dogs for search and rescue. This dashboard reads animal shelter data from a MongoDB database and lets them filter the dogs by rescue type: water rescue, mountain or wilderness rescue, and disaster or individual tracking. The results show up in a data table, a pie chart of breeds and a map.

The aacuser login is hard coded in the notebook because the assignment asked for it. In a real project I would keep it in an environment variable instead.

## Reflection

### How do you write programs that are maintainable, readable, and adaptable?

I try to keep each part of a program doing one job, give things clear names, and add comments that explain why the code does something, not just what it does. I also add error handling so one bad input or a lost connection doesn't crash the whole program.

The CRUD Python module from Project One is a good example. All the database code lives in one class, AnimalShelter, with four methods: create, read, update and delete. Each one checks its input, catches MongoDB errors, and returns something simple like True or False, a list, or a count. In Project Two the dashboard never had to deal with connections or PyMongo. It just called `db.read(query)` and got back a list of dogs, which kept the dashboard code short and easy to follow.

Working this way paid off more than once. When my notebook kept loading an old copy of the module, I only had to fix one file. I could test the module on its own in a Jupyter notebook before the dashboard even existed. And because the host, port, database and collection are parameters, the same class can point at a different database without changing the code.

In the future I could use this module anywhere that needs the shelter data, like a small web API, an admin page where shelter staff add or update animals, or scripts that clean up the data. With a few changes it could work with other MongoDB collections too.

### How do you approach a problem as a computer scientist?

I start by making sure I understand what the client actually needs. For Grazioso Salvare, that meant reading the Dashboard Specifications Document closely, especially the Rescue Type and Preferred Dog Breeds table, since every filter came from it. Then I break the problem into smaller pieces and build them one at a time: get the data into MongoDB, write and test the CRUD module, build the data table and the map, write one query for each rescue type, and connect everything with radio buttons and callbacks. I test each piece before moving on. For the filters, I checked that every dog in the results really matched the breed, sex and age range.

This project was different from my earlier courses because it was one full stack application built over several weeks, for a client with specific requirements, where each milestone built on the one before it. Earlier assignments were usually smaller programs that stood on their own. Here I also had to deal with real data and real setup problems, like a login that kept failing and a notebook loading the wrong file.

For future database work, I would get clear requirements and some sample data first, then turn each requirement into a query and test it against the real data. I would add indexes on the fields people filter by the most, give each user only the permissions they need, and keep the database code separate from the interface so either one can change later.

### What do computer scientists do, and why does it matter?

Computer scientists solve problems with software. A lot of that is taking information that is hard to use and turning it into a tool people can actually work with.

Without this dashboard, someone at Grazioso Salvare would have to look through about 10,000 shelter records by hand to find the right dogs. Now anyone on their team can click a button and see the dogs that fit a rescue type, which breeds are in that group, and where each dog is on a map, without knowing anything about databases. That saves time, cuts down on mistakes, and makes it less likely that a good candidate gets missed. Finding the right dogs faster means more of them can be trained to help find people in emergencies. And since the code is open source here, other rescue groups could adapt it for their own work.
