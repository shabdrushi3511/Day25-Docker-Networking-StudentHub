

\# Day 25 - StudentHub Docker Networking Project



\## Project Overview



This project demonstrates how to connect two separate Docker containers using a custom Docker Bridge Network.



The application contains a frontend and a backend.



The frontend displays a StudentHub website, while the backend provides application information through a Python API.



Both containers communicate through a custom Docker network.



\## Technologies Used



\- Docker

\- Docker Networking

\- Docker Bridge Network

\- Python

\- HTML, CSS and JavaScript

\- Nginx

\- Windows PowerShell



\## Project Architecture



Browser

&#x20;  |

&#x20;  v

Frontend Container (Nginx)

&#x20;  |

&#x20;  v

Custom Docker Bridge Network

&#x20;  |

&#x20;  v

Backend Container (Python)



\## Project Structure



Day25-Docker-Networking-StudentHub/

|

|-- backend/

|   |-- app.py

|   |-- Dockerfile

|

|-- frontend/

|   |-- index.html

|   |-- Dockerfile

|   |-- nginx.conf

|

|-- README.md



\## What I Implemented



1\. Created a Python backend application.

2\. Created a StudentHub frontend website.

3\. Built separate Docker images for frontend and backend.

4\. Created a custom Docker Bridge Network.

5\. Connected both containers to the same network.

6\. Configured Nginx as a reverse proxy.

7\. Tested communication between frontend and backend.

8\. Verified successful API responses.



\## Docker Network



Network Name: studenthub-network



Network Driver: bridge



Frontend Container: studenthub-frontend



Backend Container: studenthub-backend



Frontend Port: 8080



Backend Port: 5000 (internal)



\## Docker Commands Used



Create custom network:



docker network create studenthub-network



Build backend image:



docker build -t studenthub-backend:v1 ./backend



Build frontend image:



docker build -t studenthub-frontend:v1 ./frontend



Run backend:



docker run -d --name studenthub-backend --network studenthub-network studenthub-backend:v1



Run frontend:



docker run -d --name studenthub-frontend --network studenthub-network -p 8080:80 studenthub-frontend:v1



Check containers:



docker ps



Inspect network:



docker network inspect studenthub-network



\## Final Result



The StudentHub frontend successfully communicated with the Python backend through the custom Docker Bridge Network.



The application returned the following response:



Project: StudentHub



Message: Docker Networking is working!



Status: Success



\## Key Learning



Through this project, I learned how Docker containers communicate with each other using a custom network.



I also understood the role of Nginx Reverse Proxy in forwarding requests from the frontend to the backend.



\## Learning Challenge



Day 25 - 30 Days LinkedIn Learning Challenge



