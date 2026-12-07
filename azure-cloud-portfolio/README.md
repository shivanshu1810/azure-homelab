# Azure Cloud Portfolio - Easy Version

My own small cloud project. It is a portfolio website that runs on Microsoft Azure.
Every time someone opens the page, a visitor counter goes up by 1. The count is saved in a real cloud database.

Live site: (add your Azure link here after you deploy)

## How it works

```
Visitor opens the website
        |
        v
Azure Static Web App  (the web page)
        |
        v
Azure Function  (small Python code in the cloud)
        |
        v
Cosmos DB  (saves the visitor count)
```

1. The web page asks the cloud for the visitor count.
2. The Azure Function reads the count from Cosmos DB.
3. It adds 1, saves it back, and sends the new number to the page.
4. The page shows the number.

## What I used

| Part | Azure service |
| --- | --- |
| Website | Azure Static Web Apps (free plan) |
| Code in the cloud | Azure Functions (Python) |
| Database | Azure Cosmos DB (free tier) |
| Code hosting | GitHub |
| Auto deploy | GitHub Actions (Azure sets this up for you) |

## Files in this project

```
azure-cloud-portfolio/
|-- frontend/
|   |-- index.html        the portfolio page
|   `-- style.css         the page design
|-- api/
|   |-- GetVisitorCount/
|   |   |-- __init__.py   the counter code
|   |   `-- function.json connects the code to Cosmos DB
|   |-- requirements.txt
|   `-- host.json
`-- staticwebapp.config.json
```

## How to deploy (one time, about 20 minutes)

1. In the Azure Portal, create a Cosmos DB account (free tier).
   Make a database called `portfolio` and a container called `visitors`.
   Partition key: `/id`.
2. Create a Static Web App in the Azure Portal and connect this GitHub repo.
   - App location: `frontend`
   - Api location: `api`
   - Output location: leave blank
3. In the Static Web App settings, add one app setting:
   `CosmosDbConnectionString` = your Cosmos DB connection string (from the Keys page).
4. Push any change to GitHub. GitHub Actions deploys the site for you.
5. Open your site link. The visitor counter should go up every time you refresh.

## What this project shows

- I can put a website on Azure.
- I can run code in the cloud with Azure Functions.
- I can save data in Cosmos DB.
- I can deploy with GitHub and GitHub Actions.
- This matches my AZ-900 certification (Microsoft Azure Fundamentals).

## Author

Shivanshu "Shiv" Sharma
- GitHub: https://github.com/shivanshu1810
- LinkedIn: https://www.linkedin.com/in/shivanshusharma1810
- Portfolio: https://sharmashivanshu.com/portfolio
