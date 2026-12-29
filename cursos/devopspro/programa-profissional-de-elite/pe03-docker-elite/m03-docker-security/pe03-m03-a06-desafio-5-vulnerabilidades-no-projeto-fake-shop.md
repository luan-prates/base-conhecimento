---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Docker Security"
aula: 6
titulo: "Desafio 5: Vulnerabilidades no Projeto Fake Shop com Trivy"
duracao: ""
status: material
conteudo_id: 1201
video_id: ""
temas: []
---

# Desafio 5: Vulnerabilidades no Projeto Fake Shop com Trivy

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Docker Security](pe03-m03-docker-security.md)

← [Desafio 4: Criando uma Imagem Distroless e Assinando com Cosign](../m03-docker-security/pe03-m03-a05-desafio-4-criando-uma-imagem-distroless-e.md) · [Desafio 6: Práticas para Imagem Docker Segura no Fake Shop](../m03-docker-security/pe03-m03-a07-desafio-6-praticas-para-imagem-docker-segura-no.md) →

## Conteúdo

Agora que a auditoria de segurança no projeto Kube News foi realizada, a equipe da Rota42 decidiu aplicar o mesmo processo ao [Fake Shop](https://github.com/KubeDev/fake-shop), um e-commerce fictício utilizado para demonstrações e testes de DevOps.

Assim como no primeiro desafio, a primeira etapa da auditoria será analisar as dependências da aplicação para identificar possíveis vulnerabilidades antes de avaliar a imagem Docker. Para isso, será utilizado o Trivy, uma ferramenta amplamente adotada para análise de segurança em projetos e containers.

A equipe de desenvolvimento precisa de um relatório detalhado em formato SARIF, para que as vulnerabilidades encontradas possam ser priorizadas e corrigidas.

##### Missão

1. Clonar o repositório do Fake Shop e garantir que todas as dependências estejam instaladas.
2. Utilizar o Trivy para escanear as dependências da aplicação e identificar vulnerabilidades.
3. Não analisar a imagem Docker neste momento. O foco deve ser apenas nas vulnerabilidades das dependências da aplicação.
4. Gerar um relatório no formato SARIF e salvar o arquivo como `vulnerabilities-report.sarif`.

##### Entrega

- Arquivo `vulnerabilities-report.sarif`, contendo a análise detalhada das vulnerabilidades do projeto Fake Shop.

![Estrutura de pastas](../../_materiais/1201-1.png)

---

← [Desafio 4: Criando uma Imagem Distroless e Assinando com Cosign](../m03-docker-security/pe03-m03-a05-desafio-4-criando-uma-imagem-distroless-e.md) · [Desafio 6: Práticas para Imagem Docker Segura no Fake Shop](../m03-docker-security/pe03-m03-a07-desafio-6-praticas-para-imagem-docker-segura-no.md) →
