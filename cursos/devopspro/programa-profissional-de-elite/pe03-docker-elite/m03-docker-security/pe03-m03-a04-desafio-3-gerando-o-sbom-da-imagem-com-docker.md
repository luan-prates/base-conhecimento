---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Docker Security"
aula: 4
titulo: "Desafio 3: Gerando o SBOM da Imagem com Docker Scout"
duracao: ""
status: material
conteudo_id: 1199
video_id: ""
temas: []
---

# Desafio 3: Gerando o SBOM da Imagem com Docker Scout

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Docker Security](pe03-m03-docker-security.md)

← [Desafio 2: Aplicando Boas Práticas para uma Imagem Docker Segura](../m03-docker-security/pe03-m03-a03-desafio-2-aplicando-boas-praticas-para-uma-imagem.md) · [Desafio 4: Criando uma Imagem Distroless e Assinando com Cosign](../m03-docker-security/pe03-m03-a05-desafio-4-criando-uma-imagem-distroless-e.md) →

## Conteúdo

Após a aplicação de boas práticas na construção da imagem Docker do Kube News, a equipe agora precisa garantir transparência e rastreabilidade sobre os componentes presentes na imagem.

Para isso, será necessário gerar um SBOM (Software Bill of Materials), um documento que lista todas as dependências da imagem, incluindo pacotes do sistema operacional e bibliotecas da aplicação. Esse SBOM permitirá que a equipe monitore possíveis vulnerabilidades futuras, garantindo que nenhuma dependência desatualizada passe despercebida.

O SBOM será gerado utilizando o Docker Scout, que permite a análise detalhada da imagem e a exportação do relatório para um formato compatível com auditorias de segurança.

##### Missão

1. Utilizar o Docker Scout para gerar um SBOM detalhado da imagem Docker do Kube News.
2. Exportar o relatório no formato JSON para facilitar a integração com ferramentas de análise de segurança.
3. Salvar o relatório gerado no arquivo `sbom-report.json`.

##### Entrega

- Arquivo `sbom-report.json`, contendo o SBOM gerado pelo Docker Scout.

![Estrutura de pastas](../../_materiais/1199-1.png)

---

← [Desafio 2: Aplicando Boas Práticas para uma Imagem Docker Segura](../m03-docker-security/pe03-m03-a03-desafio-2-aplicando-boas-praticas-para-uma-imagem.md) · [Desafio 4: Criando uma Imagem Distroless e Assinando com Cosign](../m03-docker-security/pe03-m03-a05-desafio-4-criando-uma-imagem-distroless-e.md) →
