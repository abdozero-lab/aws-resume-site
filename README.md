# Resume website on AWS

My resume as a website, hosted on AWS with a working visitor counter and automatic deployment from GitHub.

**Live site: https://d37iv5c48xyk3n.cloudfront.net**

![The live website with the visitor counter at the bottom](docs/images/live-site.png)

## Architecture

```mermaid
flowchart LR
    visitor["Visitor's browser"]
    dev["Push to main"]

    subgraph aws["AWS (eu-north-1, CloudFront is global)"]
        cf["CloudFront<br/>HTTPS"]
        s3["S3<br/>private bucket"]
        api["API Gateway<br/>GET /count"]
        fn["Lambda<br/>Python"]
        db[("DynamoDB<br/>visitor count")]
    end

    gha["GitHub Actions"]

    visitor -->|opens the site| cf
    cf -->|gets the files| s3
    visitor -->|asks for the count| api
    api --> fn
    fn -->|adds 1| db

    dev --> gha
    gha -->|copies the files| s3
    gha -->|clears the cache| cf
```

## How it works

1. **The website** is plain HTML, CSS and JavaScript. The files are in a private S3 bucket, and CloudFront serves them over HTTPS.
2. **The visitor counter** runs each time the page loads. The page calls an API Gateway address, which runs a Python Lambda function. The function adds 1 to a number in DynamoDB and returns the new total. It counts page loads, not unique visitors.
3. **Deployment** is automatic. Each push to `main` starts a GitHub Actions workflow that copies `site/` to S3 and clears the CloudFront cache.

## Security choices

- **No AWS keys in GitHub.** GitHub Actions signs in through OpenID Connect (OIDC) and gets temporary credentials.
- **Small permissions.** The Lambda role can only write logs and update the one DynamoDB table. The deploy role can only update this site's bucket and clear this distribution's cache.
- **Private bucket.** Visitors reach the files through CloudFront, not directly from S3.
- **Limited cross-origin access (CORS).** Browsers let only this website read the API's answer.

## Screenshots

**The Lambda function returning the new count**

![Successful Lambda test with status code 200 and a count of 1](docs/images/lambda-test.png)

**An automatic deployment with GitHub Actions**

![GitHub Actions run with every deployment step completed](docs/images/automatic-deployment.png)

## What is in this repository

| Path | What it is |
| --- | --- |
| [`site/`](site) | The website: HTML, CSS and the counter's JavaScript |
| [`backend/lambda_function.py`](backend/lambda_function.py) | The visitor counter function |
| [`backend/`](backend) `*.json` | IAM policies, with placeholders instead of real account details |
| [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) | The automatic deployment |

## About this project

I built this as a guided, hands-on project to practise AWS. I started from prepared starter code, then set up and connected the AWS services, tested the counter and set up the deployment.
