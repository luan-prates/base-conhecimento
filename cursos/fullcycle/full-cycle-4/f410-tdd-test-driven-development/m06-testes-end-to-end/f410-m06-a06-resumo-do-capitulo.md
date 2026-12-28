---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testes end to end"
aula: 6
titulo: "Resumo do capítulo"
duracao: ""
status: material
conteudo_id: 15094
video_id: ""
temas: []
---

# Resumo do capítulo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testes end to end](f410-m06-testes-end-to-end.md)

← [Considerações finais](../m06-testes-end-to-end/f410-m06-a05-consideracoes-finais.md) · [Desafio técnico](../m07-desafio-tecnico/f410-m07-a01-desafio-tecnico.md) →

## Conteúdo

#### Visão Geral

Este capítulo explora, passo a passo, como implementar **Testes End-to-End (E2E)** no nosso projeto de reservas. Enquanto os capítulos anteriores focaram em testes unitários e de integração para repositórios e serviços, aqui vamos validar o fluxo completo da aplicação, desde a recepção de uma requisição HTTP até a persistência dos dados no banco. Os testes E2E asseguram que todas as camadas da aplicação — **Controllers**, **Serviços**, **Repositórios** e **Entidades de Domínio** — interajam corretamente, proporcionando uma experiência de uso consistente e confiável.

Adotaremos o **Test-Driven Development (TDD)**, escrevendo os testes antes de implementar as funcionalidades. Isso nos ajudará a direcionar o desenvolvimento e garantir que cada parte da aplicação atenda aos requisitos especificados.

#### O Que é um Controller

Antes de mergulharmos nos testes E2E, é fundamental entender o papel dos **Controllers** na arquitetura de uma aplicação.

##### Definição e Função do Controller

Um **Controller** é uma camada intermediária que recebe as requisições do cliente (seja via HTTP, CLI, gRPC, etc.), processa essas requisições, interage com a lógica de negócio (**Serviços**) e retorna uma resposta apropriada. Ele atua como um **orquestrador**, coordenando a comunicação entre diferentes partes da aplicação.

##### Controllers em Diferentes Contextos

Embora no nosso projeto os controllers estejam associados a rotas HTTP no Express, eles não são exclusivos para APIs web. Controllers podem ser utilizados em diversos contextos, como:

- **CLI (Command Line Interface):** Recebem comandos do usuário no terminal e executam ações correspondentes.
- **gRPC:** Manipulam requisições e respostas em um protocolo de comunicação de alto desempenho.
- **WebSockets:** Gerenciam comunicações bidirecionais entre cliente e servidor.

Essa flexibilidade torna os controllers uma parte essencial para manter a separação de responsabilidades e facilitar a manutenção e escalabilidade da aplicação.

#### Configuração do Ambiente de Teste E2E

##### Ferramentas Utilizadas

Para implementar os testes E2E, utilizaremos as seguintes ferramentas:

- **Express:** Framework web para Node.js que servirá como nosso servidor.
- **SuperTest:** Biblioteca para testar APIs HTTP, permitindo simular requisições e verificar respostas.
- **Jest:** Framework de testes que executará nossos testes E2E.
- **TypeORM com SQLite em Memória:** Para simular o banco de dados durante os testes, garantindo isolamento e velocidade.

##### Estrutura dos Testes E2E

Os testes E2E serão organizados na pasta `src/infrastructure/web`, especificamente no arquivo `booking_controller_e2e.test.ts`. Este arquivo conterá todos os testes que validam o comportamento das rotas relacionadas a reservas.

A seguir, apresentaremos a criação dos testes seguindo a abordagem TDD, onde cada teste guia a implementação necessária para que a funcionalidade funcione conforme esperado.

#### Implementando Testes End-to-End com TDD

Vamos seguir o fluxo do **Test-Driven Development (TDD)** para implementar nossos testes E2E. Isso significa que escreveremos os testes antes de implementar as funcionalidades, garantindo que cada parte do código atenda aos requisitos especificados.

##### Primeiro Teste E2E: Criando uma Reserva com Sucesso

Iniciaremos com um teste que verifica se conseguimos criar uma reserva com sucesso.

##### Escrevendo o Teste

Crie o arquivo `booking_controller_e2e.test.ts` na pasta `src/infrastructure/web/` e adicione o seguinte conteúdo:

```

// src/infrastructure/web/booking_controller_e2e.test.ts
import express from "express";
import request from "supertest";
import { DataSource } from "typeorm";
import { TypeORMBookingRepository } from "../repositories/typeorm_booking_repository";
import { TypeORMPropertyRepository } from "../repositories/typeorm_property_repository";
import { TypeORMUserRepository } from "../repositories/typeorm_user_repository";
import { BookingService } from "../../application/services/booking_service";
import { PropertyService } from "../../application/services/property_service";
import { UserService } from "../../application/services/user_service";
import { BookingEntity } from "../persistence/entities/booking_entity";
import { PropertyEntity } from "../persistence/entities/property_entity";
import { UserEntity } from "../persistence/entities/user_entity";
import { BookingController } from "./booking_controller";

const app = express();
app.use(express.json());

let dataSource: DataSource;
let bookingRepository: TypeORMBookingRepository;
let propertyRepository: TypeORMPropertyRepository;
let userRepository: TypeORMUserRepository;
let bookingService: BookingService;
let propertyService: PropertyService;
let userService: UserService;
let bookingController: BookingController;

beforeAll(async () => {
  dataSource = new DataSource({
    type: "sqlite",
    database: ":memory:",
    dropSchema: true,
    entities: [BookingEntity, PropertyEntity, UserEntity],
    synchronize: true,
    logging: false,
  });

  await dataSource.initialize();

  bookingRepository = new TypeORMBookingRepository(
    dataSource.getRepository(BookingEntity)
  );
  propertyRepository = new TypeORMPropertyRepository(
    dataSource.getRepository(PropertyEntity)
  );
  userRepository = new TypeORMUserRepository(
    dataSource.getRepository(UserEntity)
  );

  propertyService = new PropertyService(propertyRepository);
  userService = new UserService(userRepository);
  bookingService = new BookingService(
    bookingRepository,
    propertyService,
    userService
  );

  bookingController = new BookingController(bookingService);

  app.post("/bookings", (req, res, next) => {
    bookingController.createBooking(req, res).catch((err) => next(err));
  });

  app.post("/bookings/:id/cancel", (req, res, next) => {
    bookingController.cancelBooking(req, res).catch((err) => next(err));
  });
});

afterAll(async () => {
  await dataSource.destroy();
});

describe("BookingController E2E", () => {
  beforeAll(async () => {
    const propertyRepo = dataSource.getRepository(PropertyEntity);
    const userRepo = dataSource.getRepository(UserEntity);
    const bookingRepo = dataSource.getRepository(BookingEntity);

    await bookingRepo.clear();
    await propertyRepo.clear();
    await userRepo.clear();

    await propertyRepo.save({
      id: "1",
      name: "Propriedade de Teste",
      description: "Um lugar incrível para ficar",
      maxGuests: 5,
      basePricePerNight: 100,
    });

    await userRepo.save({
      id: "1",
      name: "Usuário de Teste",
    });
  });

  it("deve criar uma reserva com sucesso", async () => {
    const response = await request(app).post("/bookings").send({
      propertyId: "1",
      guestId: "1",
      startDate: "2024-12-20",
      endDate: "2024-12-25",
      guestCount: 2,
    });

    expect(response.status).toBe(201);
    expect(response.body.message).toBe("Booking created successfully");
    expect(response.body.booking).toHaveProperty("id");
    expect(response.body.booking).toHaveProperty("totalPrice");
  });
});
```

##### Explicação do Teste

1. **Configuração do Ambiente de Teste:**

   - **Express App:** Criamos uma instância do Express e configuramos o middleware para interpretar JSON.
   - **DataSource:** Inicializamos um banco de dados SQLite em memória usando o TypeORM, garantindo que cada teste seja isolado.
   - **Repositórios e Serviços:** Instanciamos os repositórios concretos (`TypeORMBookingRepository`, `TypeORMPropertyRepository`, `TypeORMUserRepository`) e os serviços correspondentes (`BookingService`, `PropertyService`, `UserService`).
   - **BookingController:** Criamos o controller responsável pelas rotas de reservas.
   - **Rotas:** Configuramos as rotas `/bookings` para criação de reservas e `/bookings/:id/cancel` para cancelamento, ligando-as aos métodos do `BookingController`.
2. **Preparação dos Dados de Teste:**

   - Antes de executar os testes, limpamos as tabelas e inserimos uma propriedade e um usuário de teste para serem utilizados na criação da reserva.
3. **Execução do Teste:**

   - **Requisição POST /bookings:** Enviamos uma requisição para criar uma reserva com dados válidos.
   - **Asserções:**

      - Verificamos se o status HTTP retornado é `201` (Created).
      - Confirmamos que a mensagem de sucesso está correta.
      - Garantimos que o objeto `booking` retornado possui as propriedades `id` e `totalPrice`, indicando que a reserva foi criada corretamente.

##### Rodando o Teste

Como ainda não implementamos o método `createBooking` no `BookingController`, este teste deve falhar inicialmente. Para verificar, execute:

```

npm test
```

**Resultado Esperado:**

- O teste **"deve criar uma reserva com sucesso"** deve falhar, indicando que a rota `/bookings` ainda não está implementada corretamente.

##### Implementando o Controller para Passar o Teste

Agora, vamos implementar o método `createBooking` no `BookingController` para fazer o teste passar.

##### Implementação Inicial do Controller

Crie o arquivo `booking_controller.ts` na pasta `src/infrastructure/web/` e adicione o seguinte conteúdo:

```

// src/infrastructure/web/booking_controller.ts
import { CreateBookingDTO } from "../../application/dtos/create_booking_dto";
import { BookingService } from "../../application/services/booking_service";
import { Request, Response } from "express";

export class BookingController {
  private bookingService: BookingService;

  constructor(bookingService: BookingService) {
    this.bookingService = bookingService;
  }

  async createBooking(req: Request, res: Response): Promise<Response> {
    // Implementação inicial vazia
    return res.status(501).json({ message: "Not Implemented" });
  }

  async cancelBooking(req: Request, res: Response): Promise<Response> {
    // Implementação inicial vazia
    return res.status(501).json({ message: "Not Implemented" });
  }
}
```

##### Executando o Teste e Validando a Falha

Com o método `createBooking` retornando `501 Not Implemented`, rodamos novamente o teste para confirmar que ele falha conforme esperado.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve criar uma reserva com sucesso"** deve falhar, indicando que a rota `/bookings` ainda não está implementada corretamente.

##### Implementando a Criação da Reserva no Controller

Vamos agora implementar o método `createBooking` no `BookingController` para que ele interaja com o `BookingService` e processe a criação da reserva.

Atualize o arquivo `booking_controller.ts` com a seguinte implementação:

```

// src/infrastructure/web/booking_controller.ts
import { CreateBookingDTO } from "../../application/dtos/create_booking_dto";
import { BookingService } from "../../application/services/booking_service";
import { Request, Response } from "express";

export class BookingController {
  private bookingService: BookingService;

  constructor(bookingService: BookingService) {
    this.bookingService = bookingService;
  }

  async createBooking(req: Request, res: Response): Promise<Response> {
    try {
      const startDate = new Date(req.body.startDate);
      const endDate = new Date(req.body.endDate);

      // Validação básica das datas
      if (isNaN(startDate.getTime()) || isNaN(endDate.getTime())) {
        return res
          .status(400)
          .json({ message: "Data de início ou fim inválida." });
      }

      const dto: CreateBookingDTO = {
        propertyId: req.body.propertyId,
        guestId: req.body.guestId,
        startDate: startDate,
        endDate: endDate,
        guestCount: req.body.guestCount,
      };

      const booking = await this.bookingService.createBooking(dto);

      return res.status(201).json({
        message: "Booking created successfully",
        booking: {
          id: booking.getId(),
          propertyId: booking.getProperty().getId(),
          guestId: booking.getGuest().getId(),
          startDate: booking.getDateRange().getStartDate(),
          endDate: booking.getDateRange().getEndDate(),
          guestCount: booking.getGuestCount(),
          totalPrice: booking.getTotalPrice(),
          status: booking.getStatus(),
        },
      });
    } catch (error: any) {
      return res
        .status(400)
        .json({ message: error.message || "An unexpected error occurred" });
    }
  }

  async cancelBooking(req: Request, res: Response): Promise<Response> {
    // Implementação inicial vazia
    return res.status(501).json({ message: "Not Implemented" });
  }
}
```

##### Explicação da Implementação

1. **Parsing e Validação de Datas:**

   - Convertemos as strings `startDate` e `endDate` em objetos `Date`.
   - Verificamos se as datas são válidas. Se não forem, retornamos um erro `400` com a mensagem apropriada.
2. **Construção do DTO:**

   - Criamos um objeto `CreateBookingDTO` com os dados recebidos na requisição.
3. **Chamada ao Serviço de Reserva:**

   - Utilizamos o `BookingService` para criar a reserva com os dados fornecidos.
4. **Resposta de Sucesso:**

   - Se tudo ocorrer bem, retornamos um status `201` com uma mensagem de sucesso e detalhes da reserva criada.
5. **Tratamento de Erros:**

   - Capturamos qualquer exceção lançada durante o processo e retornamos um erro `400` com a mensagem correspondente.

##### Executando o Teste e Validando a Passagem

Com o método `createBooking` implementado, rodamos novamente o teste para verificar se ele agora passa.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve criar uma reserva com sucesso"** deve passar, indicando que a rota `/bookings` está funcionando conforme o esperado.

##### Adicionando Testes para Cenários Negativos

Agora que temos o teste de sucesso passando, vamos adicionar testes para cenários onde a criação da reserva deve falhar.

##### Teste: Retornar Erro ao Criar Reserva com Data Inválida

**Descrição:** Verificar se a aplicação retorna um erro `400` quando as datas de início ou fim são inválidas.

##### Escrevendo o Teste

Adicione o seguinte teste ao arquivo `booking_controller_e2e.test.ts`:

```

it("deve retornar 400 ao tentar criar uma reserva com data de início inválida", async () => {
  const response = await request(app).post("/bookings").send({
    propertyId: "1",
    guestId: "1",
    startDate: "invalid-date",
    endDate: "2024-12-25",
    guestCount: 2,
  });

  expect(response.status).toBe(400);
  expect(response.body.message).toBe("Data de início ou fim inválida.");
});
```

##### Executando o Teste e Validando a Passagem

Como já implementamos a validação de datas no `BookingController`, este teste deve passar sem alterações adicionais.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve retornar 400 ao tentar criar uma reserva com data de início inválida"** deve passar, confirmando que a validação está funcionando corretamente.

##### Teste: Retornar Erro ao Criar Reserva com Número de Hóspedes Inválido

**Descrição:** Garantir que a aplicação retorne um erro `400` quando o número de hóspedes é zero ou negativo.

##### Escrevendo o Teste

Adicione o seguinte teste ao arquivo `booking_controller_e2e.test.ts`:

```

it("deve retornar 400 ao tentar criar uma reserva com número de hóspedes inválido", async () => {
  const response = await request(app).post("/bookings").send({
    propertyId: "1",
    guestId: "1",
    startDate: "2024-12-20",
    endDate: "2024-12-25",
    guestCount: 0,
  });

  expect(response.status).toBe(400);
  expect(response.body.message).toBe(
    "O número de hóspedes deve ser maior que zero."
  );
});
```

##### Implementando a Validação no Serviço

Para que este teste passe, precisamos garantir que o `BookingService` valide o número de hóspedes e lance uma exceção caso seja inválido.

Atualize o arquivo `booking_service.ts` na pasta `src/application/services/` com a seguinte implementação:

```

// src/application/services/booking_service.ts
import { Booking } from "../../domain/entities/booking";
import { BookingRepository } from "../../domain/repositories/booking_repository";
import { DateRange } from "../../domain/value_objects/date_range";
import { CreateBookingDTO } from "../dtos/create_booking_dto";
import { PropertyService } from "./property_service";
import { UserService } from "./user_service";
import { v4 as uuidv4 } from "uuid";

export class BookingService {
  constructor(
    private readonly bookingRepository: BookingRepository,
    private readonly propertyService: PropertyService,
    private readonly userService: UserService
  ) {}

  async createBooking(dto: CreateBookingDTO): Promise<Booking> {
    const property = await this.propertyService.findPropertyById(
      dto.propertyId
    );
    if (!property) {
      throw new Error("Propriedade não encontrada.");
    }

    const guest = await this.userService.findUserById(dto.guestId);
    if (!guest) {
      throw new Error("Usuário não encontrado.");
    }

    // Validação do número de hóspedes
    if (dto.guestCount <= 0) {
      throw new Error("O número de hóspedes deve ser maior que zero.");
    }

    const dateRange = new DateRange(dto.startDate, dto.endDate);

    const booking = new Booking(
      uuidv4(),
      property,
      guest,
      dateRange,
      dto.guestCount
    );

    await this.bookingRepository.save(booking);
    return booking;
  }

  async cancelBooking(bookingId: string): Promise<void> {
    const booking = await this.bookingRepository.findById(bookingId);

    if (!booking) {
      throw new Error("Reserva não encontrada.");
    }

    booking.cancel(new Date());
    await this.bookingRepository.save(booking);
  }
}
```

##### Explicação da Implementação

1. **Validação do Número de Hóspedes:**

   - Adicionamos uma verificação para garantir que `guestCount` seja maior que zero.
   - Se `guestCount` for menor ou igual a zero, lançamos uma exceção com a mensagem "O número de hóspedes deve ser maior que zero."
2. **Tratamento da Exceção no Controller:**

   - O `BookingController` já captura exceções lançadas pelo serviço e retorna um erro `400` com a mensagem correspondente.

##### Executando o Teste e Validando a Passagem

Com a validação implementada no `BookingService`, rodamos novamente os testes para verificar se o novo teste passa.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve retornar 400 ao tentar criar uma reserva com número de hóspedes inválido"** deve passar, indicando que a validação está funcionando corretamente.

##### Teste: Retornar Erro ao Criar Reserva com `propertyId` Inválido

**Descrição:** Confirmar que a aplicação retorna um erro `400` quando o `propertyId` fornecido não existe no banco de dados.

##### Escrevendo o Teste

Adicione o seguinte teste ao arquivo `booking_controller_e2e.test.ts`:

```

it("deve retornar 400 ao tentar criar uma reserva com propertyId inválido", async () => {
  const response = await request(app).post("/bookings").send({
    propertyId: "invalid-id",
    guestId: "1",
    startDate: "2024-12-20",
    endDate: "2024-12-25",
    guestCount: 2,
  });

  expect(response.status).toBe(400);
  expect(response.body.message).toBe("Propriedade não encontrada.");
});
```

##### Executando o Teste e Validando a Passagem

Como já implementamos a verificação de `propertyId` no `BookingService`, este teste deve passar sem alterações adicionais.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve retornar 400 ao tentar criar uma reserva com propertyId inválido"** deve passar, confirmando que a aplicação lida corretamente com `propertyId` inexistente.

##### Implementando o Cancelamento de Reservas

Agora, vamos implementar a funcionalidade de cancelamento de reservas, seguindo o fluxo TDD.

##### Escrevendo o Teste E2E para Cancelar uma Reserva com Sucesso

Adicione o seguinte teste ao arquivo `booking_controller_e2e.test.ts`:

```

it("deve cancelar uma reserva", async () => {
  // Primeiro, criaremos uma reserva válida
  const createResponse = await request(app).post("/bookings").send({
    propertyId: "1",
    guestId: "1",
    startDate: "2024-12-20",
    endDate: "2024-12-25",
    guestCount: 2,
  });

  const bookingId = createResponse.body.booking.id;

  // Agora, cancelaremos a reserva criada
  const cancelResponse = await request(app).post(
    `/bookings/${bookingId}/cancel`
  );

  expect(cancelResponse.status).toBe(200);
  expect(cancelResponse.body.message).toBe("Reserva cancelada com sucesso.");
});
```

##### Executando o Teste e Validando a Falha

Como ainda não implementamos o método `cancelBooking` no `BookingController`, este teste deve falhar inicialmente.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve cancelar uma reserva"** deve falhar, indicando que a rota `/bookings/:id/cancel` ainda não está implementada corretamente.

##### Implementando o Método `cancelBooking` no Controller

Atualize o arquivo `booking_controller.ts` com a seguinte implementação:

```

// src/infrastructure/web/booking_controller.ts
import { CreateBookingDTO } from "../../application/dtos/create_booking_dto";
import { BookingService } from "../../application/services/booking_service";
import { Request, Response } from "express";

export class BookingController {
  private bookingService: BookingService;

  constructor(bookingService: BookingService) {
    this.bookingService = bookingService;
  }

  async createBooking(req: Request, res: Response): Promise<Response> {
    try {
      const startDate = new Date(req.body.startDate);
      const endDate = new Date(req.body.endDate);

      // Validação básica das datas
      if (isNaN(startDate.getTime()) || isNaN(endDate.getTime())) {
        return res
          .status(400)
          .json({ message: "Data de início ou fim inválida." });
      }

      const dto: CreateBookingDTO = {
        propertyId: req.body.propertyId,
        guestId: req.body.guestId,
        startDate: startDate,
        endDate: endDate,
        guestCount: req.body.guestCount,
      };

      const booking = await this.bookingService.createBooking(dto);

      return res.status(201).json({
        message: "Booking created successfully",
        booking: {
          id: booking.getId(),
          propertyId: booking.getProperty().getId(),
          guestId: booking.getGuest().getId(),
          startDate: booking.getDateRange().getStartDate(),
          endDate: booking.getDateRange().getEndDate(),
          guestCount: booking.getGuestCount(),
          totalPrice: booking.getTotalPrice(),
          status: booking.getStatus(),
        },
      });
    } catch (error: any) {
      return res
        .status(400)
        .json({ message: error.message || "An unexpected error occurred" });
    }
  }

  async cancelBooking(req: Request, res: Response): Promise<Response> {
    try {
      const bookingId = req.params.id;
      await this.bookingService.cancelBooking(bookingId);

      return res
        .status(200)
        .json({ message: "Reserva cancelada com sucesso." });
    } catch (error: any) {
      return res.status(400).json({ message: "Reserva não encontrada." });
    }
  }
}
```

##### Explicação da Implementação

1. **Recepção da Requisição:**

   - Extraímos o `bookingId` dos parâmetros da URL (`req.params.id`).
2. **Chamada ao Serviço de Cancelamento:**

   - Utilizamos o `BookingService` para cancelar a reserva com o `bookingId` fornecido.
3. **Resposta de Sucesso:**

   - Se o cancelamento for bem-sucedido, retornamos um status `200` com uma mensagem de sucesso.
4. **Tratamento de Erros:**

   - Se a reserva não for encontrada ou ocorrer algum erro durante o processo, capturamos a exceção e retornamos um erro `400` com a mensagem apropriada.

##### Implementando o Método de Cancelamento no Serviço

Certifique-se de que o método `cancelBooking` no `BookingService` está implementado conforme necessário para lidar com o cancelamento de reservas.

Já implementamos anteriormente:

```

// src/application/services/booking_service.ts
import { Booking } from "../../domain/entities/booking";
import { BookingRepository } from "../../domain/repositories/booking_repository";
import { DateRange } from "../../domain/value_objects/date_range";
import { CreateBookingDTO } from "../dtos/create_booking_dto";
import { PropertyService } from "./property_service";
import { UserService } from "./user_service";
import { v4 as uuidv4 } from "uuid";

export class BookingService {
  constructor(
    private readonly bookingRepository: BookingRepository,
    private readonly propertyService: PropertyService,
    private readonly userService: UserService
  ) {}

  async createBooking(dto: CreateBookingDTO): Promise<Booking> {
    const property = await this.propertyService.findPropertyById(
      dto.propertyId
    );
    if (!property) {
      throw new Error("Propriedade não encontrada.");
    }

    const guest = await this.userService.findUserById(dto.guestId);
    if (!guest) {
      throw new Error("Usuário não encontrado.");
    }

    // Validação do número de hóspedes
    if (dto.guestCount <= 0) {
      throw new Error("O número de hóspedes deve ser maior que zero.");
    }

    const dateRange = new DateRange(dto.startDate, dto.endDate);

    const booking = new Booking(
      uuidv4(),
      property,
      guest,
      dateRange,
      dto.guestCount
    );

    await this.bookingRepository.save(booking);
    return booking;
  }

  async cancelBooking(bookingId: string): Promise<void> {
    const booking = await this.bookingRepository.findById(bookingId);

    if (!booking) {
      throw new Error("Reserva não encontrada.");
    }

    booking.cancel(new Date());
    await this.bookingRepository.save(booking);
  }
}
```

##### Executando o Teste e Validando a Passagem

Com o método `cancelBooking` implementado, rodamos novamente o teste para verificar se ele passa.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve cancelar uma reserva"** deve passar, indicando que a rota `/bookings/:id/cancel` está funcionando conforme o esperado.

##### Teste: Retornar Erro ao Cancelar Reserva Inexistente

**Descrição:** Garantir que a aplicação retorne um erro `400` ao tentar cancelar uma reserva que não existe.

##### Escrevendo o Teste

Adicione o seguinte teste ao arquivo `booking_controller_e2e.test.ts`:

```

it("deve retornar 400 ao cancelar uma reserva inexistente", async () => {
  const cancelResponse = await request(app).post(`/bookings/999/cancel`);

  expect(cancelResponse.status).toBe(400);
  expect(cancelResponse.body.message).toBe("Reserva não encontrada.");
});
```

##### Executando o Teste e Validando a Passagem

Como já implementamos a verificação no `BookingService` para reservas inexistentes, este teste deve passar sem alterações adicionais.

```

npm test
```

**Resultado Esperado:**

- O teste **"deve retornar 400 ao cancelar uma reserva inexistente"** deve passar, confirmando que a aplicação lida corretamente com tentativas de cancelar reservas inexistentes.

#### Revisão Completa dos Arquivos de Teste E2E

A seguir, apresentamos o conteúdo completo do arquivo de testes E2E, incorporando todos os cenários discutidos.

##### Arquivo Completo de Testes E2E

```

// src/infrastructure/web/booking_controller_e2e.test.ts
import express from "express";
import request from "supertest";
import { DataSource } from "typeorm";
import { TypeORMBookingRepository } from "../repositories/typeorm_booking_repository";
import { TypeORMPropertyRepository } from "../repositories/typeorm_property_repository";
import { TypeORMUserRepository } from "../repositories/typeorm_user_repository";
import { BookingService } from "../../application/services/booking_service";
import { PropertyService } from "../../application/services/property_service";
import { UserService } from "../../application/services/user_service";
import { BookingEntity } from "../persistence/entities/booking_entity";
import { PropertyEntity } from "../persistence/entities/property_entity";
import { UserEntity } from "../persistence/entities/user_entity";
import { BookingController } from "./booking_controller";

const app = express();
app.use(express.json());

let dataSource: DataSource;
let bookingRepository: TypeORMBookingRepository;
let propertyRepository: TypeORMPropertyRepository;
let userRepository: TypeORMUserRepository;
let bookingService: BookingService;
let propertyService: PropertyService;
let userService: UserService;
let bookingController: BookingController;

beforeAll(async () => {
  dataSource = new DataSource({
    type: "sqlite",
    database: ":memory:",
    dropSchema: true,
    entities: [BookingEntity, PropertyEntity, UserEntity],
    synchronize: true,
    logging: false,
  });

  await dataSource.initialize();

  bookingRepository = new TypeORMBookingRepository(
    dataSource.getRepository(BookingEntity)
  );
  propertyRepository = new TypeORMPropertyRepository(
    dataSource.getRepository(PropertyEntity)
  );
  userRepository = new TypeORMUserRepository(
    dataSource.getRepository(UserEntity)
  );

  propertyService = new PropertyService(propertyRepository);
  userService = new UserService(userRepository);
  bookingService = new BookingService(
    bookingRepository,
    propertyService,
    userService
  );

  bookingController = new BookingController(bookingService);

  app.post("/bookings", (req, res, next) => {
    bookingController.createBooking(req, res).catch((err) => next(err));
  });

  app.post("/bookings/:id/cancel", (req, res, next) => {
    bookingController.cancelBooking(req, res).catch((err) => next(err));
  });
});

afterAll(async () => {
  await dataSource.destroy();
});

describe("BookingController E2E", () => {
  beforeAll(async () => {
    const propertyRepo = dataSource.getRepository(PropertyEntity);
    const userRepo = dataSource.getRepository(UserEntity);
    const bookingRepo = dataSource.getRepository(BookingEntity);

    await bookingRepo.clear();
    await propertyRepo.clear();
    await userRepo.clear();

    await propertyRepo.save({
      id: "1",
      name: "Propriedade de Teste",
      description: "Um lugar incrível para ficar",
      maxGuests: 5,
      basePricePerNight: 100,
    });

    await userRepo.save({
      id: "1",
      name: "Usuário de Teste",
    });
  });

  it("deve criar uma reserva com sucesso", async () => {
    const response = await request(app).post("/bookings").send({
      propertyId: "1",
      guestId: "1",
      startDate: "2024-12-20",
      endDate: "2024-12-25",
      guestCount: 2,
    });

    expect(response.status).toBe(201);
    expect(response.body.message).toBe("Booking created successfully");
    expect(response.body.booking).toHaveProperty("id");
    expect(response.body.booking).toHaveProperty("totalPrice");
  });

  it("deve retornar 400 ao tentar criar uma reserva com data de início inválida", async () => {
    const response = await request(app).post("/bookings").send({
      propertyId: "1",
      guestId: "1",
      startDate: "invalid-date",
      endDate: "2024-12-25",
      guestCount: 2,
    });

    expect(response.status).toBe(400);
    expect(response.body.message).toBe("Data de início ou fim inválida.");
  });

  it("deve retornar 400 ao tentar criar uma reserva com data de fim inválida", async () => {
    const response = await request(app).post("/bookings").send({
      propertyId: "1",
      guestId: "1",
      startDate: "2024-12-20",
      endDate: "invalid-date",
      guestCount: 2,
    });

    expect(response.status).toBe(400);
    expect(response.body.message).toBe("Data de início ou fim inválida.");
  });

  it("deve retornar 400 ao tentar criar uma reserva com número de hóspedes inválido", async () => {
    const response = await request(app).post("/bookings").send({
      propertyId: "1",
      guestId: "1",
      startDate: "2024-12-20",
      endDate: "2024-12-25",
      guestCount: 0,
    });

    expect(response.status).toBe(400);
    expect(response.body.message).toBe(
      "O número de hóspedes deve ser maior que zero."
    );
  });

  it("deve retornar 400 ao tentar criar uma reserva com propertyId inválido", async () => {
    const response = await request(app).post("/bookings").send({
      propertyId: "invalid-id",
      guestId: "1",
      startDate: "2024-12-20",
      endDate: "2024-12-25",
      guestCount: 2,
    });

    expect(response.status).toBe(400);
    expect(response.body.message).toBe("Propriedade não encontrada.");
  });

  it("deve cancelar uma reserva", async () => {
    // Primeiro, criaremos uma reserva válida
    const createResponse = await request(app).post("/bookings").send({
      propertyId: "1",
      guestId: "1",
      startDate: "2024-12-20",
      endDate: "2024-12-25",
      guestCount: 2,
    });

    const bookingId = createResponse.body.booking.id;

    // Agora, cancelaremos a reserva criada
    const cancelResponse = await request(app).post(
      `/bookings/${bookingId}/cancel`
    );

    expect(cancelResponse.status).toBe(200);
    expect(cancelResponse.body.message).toBe("Reserva cancelada com sucesso.");
  });

  it("deve retornar 400 ao cancelar uma reserva inexistente", async () => {
    const cancelResponse = await request(app).post(`/bookings/999/cancel`);

    expect(cancelResponse.status).toBe(400);
    expect(cancelResponse.body.message).toBe("Reserva não encontrada.");
  });
});
```

##### Explicação Detalhada dos Testes

1. **Setup Inicial (`beforeAll`):**

   - **Instância do Express:** Configuramos o middleware para interpretar JSON.
   - **DataSource:** Inicializamos o TypeORM com SQLite em memória, sincronizando as entidades e garantindo que o esquema seja limpo antes dos testes.
   - **Repositórios e Serviços:** Instanciamos os repositórios concretos e os serviços necessários para a lógica de negócio.
   - **BookingController:** Criamos o controller que gerencia as rotas relacionadas a reservas.
   - **Rotas:** Definimos as rotas `/bookings` para criação e `/bookings/:id/cancel` para cancelamento de reservas, ligando-as aos métodos do controller.
2. **Preparação dos Dados de Teste (`beforeAll` dentro do `describe`):**

   - **Limpeza das Tabelas:** Garantimos que as tabelas estejam vazias antes de cada execução.
   - **Inserção de Dados Básicos:** Adicionamos uma propriedade e um usuário de teste que serão utilizados nos testes E2E.
3. **Testes de Criação de Reserva:**

   - **Reserva com Sucesso:** Verifica se uma reserva válida é criada corretamente, retornando o status `201` e as propriedades esperadas no corpo da resposta.
   - **Reserva com Data de Início Inválida:** Garante que a aplicação retorne um erro `400` quando a data de início não é válida.
   - **Reserva com Data de Fim Inválida:** Similar ao anterior, mas para a data de fim.
   - **Reserva com Número de Hóspedes Inválido:** Assegura que a aplicação rejeita reservas com número de hóspedes igual ou menor que zero.
   - **Reserva com `propertyId` Inválido:** Confirma que a aplicação retorna um erro `400` quando o `propertyId` fornecido não existe.
4. **Testes de Cancelamento de Reserva:**

   - **Cancelamento com Sucesso:** Cria uma reserva válida e cancela-a, verificando se a resposta retorna status `200` e a mensagem correta.
   - **Cancelamento de Reserva Inexistente:** Tenta cancelar uma reserva que não existe, garantindo que a aplicação retorne um erro `400` com a mensagem apropriada.

#### Considerações Finais

Os **Testes End-to-End (E2E)** complementam os testes unitários e de integração, proporcionando uma visão holística da aplicação e assegurando que todas as camadas interajam corretamente. Ao seguir o fluxo do TDD, garantimos que cada funcionalidade seja testada e implementada de forma incremental e controlada, aumentando a confiabilidade e a qualidade do sistema.

##### Benefícios dos Testes E2E

- **Validação Completa do Fluxo:** Testam a aplicação inteira, desde a entrada até a saída, garantindo que todas as camadas interajam corretamente.
- **Detecção de Regressões:** Ao modificar o código, os testes E2E ajudam a identificar se alterações impactaram funcionalidades existentes.
- **Confiança na Aplicação:** Proporcionam maior confiança de que a aplicação funcionará conforme o esperado em ambientes de produção.

##### Boas Práticas

- **Manter Testes Isolados:** Utilize bancos de dados em memória ou ferramentas como Testcontainers para garantir que os testes não afetem o ambiente real.
- **Cobertura Abrangente:** Inclua testes para cenários positivos e negativos, garantindo que a aplicação lida corretamente com entradas válidas e inválidas.
- **Automatização:** Integre os testes E2E em pipelines de CI/CD para que sejam executados automaticamente a cada commit, garantindo a qualidade contínua do código.

---

← [Considerações finais](../m06-testes-end-to-end/f410-m06-a05-consideracoes-finais.md) · [Desafio técnico](../m07-desafio-tecnico/f410-m07-a01-desafio-tecnico.md) →
