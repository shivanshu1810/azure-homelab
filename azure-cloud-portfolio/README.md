# Azure Cloud Portfolio

I built this project to show my Azure cloud skills from my AZ-900 certification.
It is my own portfolio website with a live visitor counter that runs on Microsoft Azure.

## What I built

- **My portfolio web page** - I wrote it in HTML and CSS. It shows my name, my role and my links.
- **A visitor counter** - every time someone opens my page, the counter goes up by 1 and the number stays saved even after the page closes.
- **A cloud function** - I wrote a small Python program that runs on Azure Functions. It reads the count, adds 1, saves it and sends the new number back to my page.
- **A cloud database** - I used Azure Cosmos DB to store the visitor count.
- **Automatic deployment** - my site is connected to this GitHub repo, so when I push a change, GitHub Actions deploys it for me.

## How my project works

```
Visitor opens my website
        |
        v
Azure Static Web App  (my web page)
        |
        v
Azure Function  (my Python code)
        |
        v
Cosmos DB  (where my counter is saved)
```

## What I used

| Part of my project | What I used |
| --- | --- |
| My web page | HTML, CSS, JavaScript |
| My hosting | Azure Static Web Apps |
| My cloud code | Azure Functions with Python |
| My database | Azure Cosmos DB |
| My code hosting | GitHub |
| My deployment | GitHub Actions |

## Files in my project

```
azure-cloud-portfolio/
|-- frontend/
|   |-- index.html        my portfolio page
|   `-- style.css         my page design
|-- api/
|   |-- GetVisitorCount/
|   |   |-- __init__.py   my counter code
|   |   `-- function.json my function settings for Cosmos DB
|   |-- requirements.txt
|   `-- host.json
`-- staticwebapp.config.json
```

## Skills this project shows

- I can put a website on Microsoft Azure.
- I can write code that runs in the cloud with Azure Functions.
- I can store data in Azure Cosmos DB.
- I can connect GitHub to Azure and deploy with GitHub Actions.
- This project matches my AZ-900 - Microsoft Azure Fundamentals certification.

## Author

Shivanshu "Shiv" Sharma
- GitHub: https://github.com/shivanshu1810
- LinkedIn: https://www.linkedin.com/in/shivanshusharma1810
- Portfolio: https://sharmashivanshu.com/portfolio
