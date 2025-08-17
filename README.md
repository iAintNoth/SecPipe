# SecPipe

## 𝐈𝐓 - Questro progetto non è ultimato, quindi potrebbe non funzionare al meglio
## 𝐄𝐍 - This project is not finished, so it may not work perfectly.

## 1. 𝐈𝐓 - Scopo
𝐈𝐓 - Questo progetto implementa una pipeline CI/CD sicura per applicazioni containerizzate, con build, test, scansione sicurezza e deploy zero-downtime.

## 1. 𝐄𝐍 - Purpose
This project implements a secure CI/CD pipeline for containerized applications, including build, test, security scanning, and zero-downtime deployment.


## 2. 𝐈𝐓 - Struttura
- `src/`: codice sorgente dell’app Flask
- `tests/`: test automatici
- `Dockerfile`: containerizzazione dell’app
- `.github/workflows/ci-cd.yml`: pipeline GitHub Actions
- `terraform/`: infrastruttura come codice
- `helm/`: template Kubernetes per deploy
- `README.md`: documentazione del progetto

## 2. 𝐄𝐍 - Structure
- `src/`: Flask application source code
- `tests/`: automated tests
- `Dockerfile`: containerization of the app
- `.github/workflows/ci-cd.yml`: GitHub Actions pipeline
- `terraform/`: infrastructure as code
- `helm/`: Kubernetes templates for deployment
- `README.md`: project documentation

## 3. 𝐈𝐓 - Funzionamento della pipeline CI/CD
1. **Build e test**: ad ogni push o pull request, GitHub Actions installa le dipendenze e esegue i test.
2. **Docker build**: viene creato l’immagine del container.
3. **Scansione sicurezza**: Trivy scansiona l’immagine per vulnerabilità note.
4. **Push immagine**: immagine pronta per il deploy.
5. **Deploy Kubernetes**: il deployment usa rolling update per zero-downtime.
6. **Monitoring**: si può aggiungere Prometheus/Grafana per metriche e alerting.

## 3. 𝐄𝐍 - Pipeline Workflow
1. **Build e test**: on every push or pull request, GitHub Actions installs dependencies and runs tests.
2. **Docker build**: the container image is created.
3. **Scansione sicurezza**: Trivy scans the image for known vulnerabilities.
4. **Push immagine**: the image is ready for deployment.
5. **Deploy Kubernetes**: deployment uses rolling updates for zero downtime.
6. **Monitoring**: Prometheus/Grafana can be added for metrics and alerting.

## 4. 𝐈𝐓 - Come eseguire

### Localmente
```bash
docker build -t myapp .
docker run -p 5000:5000 myapp
Apri http://localhost:5000 per testare l’app.
```

### Con Helm
```bash
helm install myapp ./helm/myapp
```
### Terraform
```bash
cd terraform
terraform init
terraform apply
```

## 4. 𝐄𝐍 - How to Run

### Locally
```bash
docker build -t myapp .
docker run -p 5000:5000 myapp
Open http://localhost:5000 per testare l’app.
```

### With Helm
```bash
helm install myapp ./helm/myapp
```
### Terraform
```bash
cd terraform
terraform init
terraform apply
```

MIT License

Copyright (c) 2025 iAintNoth

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.