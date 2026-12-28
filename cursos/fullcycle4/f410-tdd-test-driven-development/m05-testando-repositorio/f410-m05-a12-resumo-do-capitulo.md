---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 12
titulo: "Resumo do capítulo"
duracao: ""
status: material
conteudo_id: 15093
video_id: ""
temas: []
---

# Resumo do capítulo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Verificando se todos os testes passam](../m05-testando-repositorio/f410-m05-a11-verificando-se-todos-os-testes-passam.md) · [Preparando testes E2E](../m06-testes-end-to-end/f410-m06-a01-preparando-testes-e2e.md) →

## Conteúdo

#### Visão geral

Este capítulo explora, passo a passo, como criar e testar repositórios com TDD (Test-Driven Development), utilizando o TypeORM para interagir com o banco de dados. Embora o exemplo adote o TypeORM em conjunto com SQLite em memória, a ideia do repositório se aplica a qualquer cenário de persistência (pode ser outro ORM ou consultas diretas). O essencial é que, em TDD, cada funcionalidade de acesso a dados seja implementada **apenas depois** que um teste falhe, o que direciona o design e reforça a estabilidade do sistema.

Um ponto marcante é que, na prática, com TypeORM, pode ser necessário criar vários arquivos de uma só vez para que os testes sequer sejam executáveis: classes de domínio, entidades com anotações do TypeORM, configurações do `DataSource`, repositórios e Mappers. Apesar dessa preparação, mantém-se a premissa do TDD: nenhum comportamento vai além do pedido pelo teste que falhou.

Lembrando que nesse caso, estamos usando o TypeORM, mas isso independe de framework ou linguagem de programação.

#### Configuração do Ambiente de Teste

Antes de criarmos o primeiro teste em si, vale configurar como o TypeORM será inicializado para os testes de integração. No exemplo, adotamos o SQLite em memória, pois isso traz rapidez (a cada teste o schema pode ser recriado) e simplicidade (não é preciso instalar e limpar um banco local). Cada suite de teste “sobe” esse banco em memória, cria as tabelas e, ao final, descarta tudo — preservando a independência dos testes.

Se desejássemos maior realismo, poderíamos utilizar:

1. **Banco Real em Ambiente Local ou de Teste:** com PostgreSQL ou MySQL, limpando (drop) as tabelas no `beforeAll` ou `beforeEach`.
2. **Testcontainers:** para levantar contêineres Docker que rodam o SGBD real, descartados após cada suite de teste.

Em qualquer alternativa, a essência do TDD não muda. O que varia é só a forma de preparar o ambiente para os testes de integração. Abaixo segue um exemplo de bloco inicial que costuma aparecer num arquivo de teste (usando Jest):

```

describe("AlgumRepositório", () => {
  let dataSource: DataSource;
  let algumRepositorio: AlgumRepositório;

  beforeAll(async () => {
    dataSource = new DataSource({
      type: "sqlite",
      database: ":memory:",
      dropSchema: true,
      entities: [/* Entidades aqui */],
      synchronize: true,
      logging: false
    });
    await dataSource.initialize();

    // O repositório recebe a instância do TypeORM no construtor:
    algumRepositorio = new AlgumRepositório(
      dataSource.getRepository(AlgumaEntidade)
    );
  });

  afterAll(async () => {
    await dataSource.destroy();
  });

  // Testes aqui...
});
```

#### Primeiro Teste: “deve salvar um novo usuário e recuperá-lo corretamente”

Para ilustrar o TDD na camada de repositório, vamos criar um repositório simples de usuários. O teste descreve o comportamento desejado: salvar um usuário e buscá-lo por ID. Chamaremos esse arquivo de `typeorm_user_repository.test.ts`:

```

import { DataSource } from "typeorm";
import { UserEntity } from "../persistence/entities/user_entity";
import { TypeORMUserRepository } from "./typeorm_user_repository";
import { User } from "../../domain/entities/user";

describe("TypeORMUserRepository", () => {
  let dataSource: DataSource;
  let userRepository: TypeORMUserRepository;

  beforeAll(async () => {
    dataSource = new DataSource({
      type: "sqlite",
      database: ":memory:",
      dropSchema: true,
      entities: [UserEntity],
      synchronize: true,
      logging: false,
    });
    await dataSource.initialize();

    userRepository = new TypeORMUserRepository(
      dataSource.getRepository(UserEntity)
    );
  });

  afterAll(async () => {
    await dataSource.destroy();
  });

  it("deve salvar um novo usuário e recuperá-lo corretamente", async () => {
    const userDomain = new User("1", "John Doe");
    await userRepository.save(userDomain);

    const savedUser = await userRepository.findById("1");
    expect(savedUser).not.toBeNull();
    expect(savedUser?.getId()).toBe("1");
    expect(savedUser?.getName()).toBe("John Doe");
  });
});
```

Se rodarmos agora, veremos falhas: (1) `TypeORMUserRepository` não existe ou não faz nada; (2) `UserEntity` pode estar ausente ou sem anotações. Essas falhas iniciais confirmam que o TDD está funcionando: o teste “quebra” e nos diz o que implementar.

#### Diferenças entre Entidades de Domínio e Entidades de Persistência

- **Entidade de Domínio**: representa regras e lógica de negócio (p. ex., validações de campos, invariantes). Não deve conter detalhes de banco ou anotações de ORM.
- **Entidade de Persistência**: é a classe que o TypeORM (ou outro mapeador) usa para criar e manipular tabelas. Tem anotações como `@Entity`, `@Column`, relacionamentos etc.

Isso evita poluir o domínio com dependências da infraestrutura. Se o ORM for trocado, a camada de domínio segue inalterada — apenas as classes de persistência e repositórios precisam de ajustes.

#### Criando a Entidade de Domínio `User`

```

// domain/entities/user.ts
export class User {
  private readonly id: string;
  private readonly name: string;

  constructor(id: string, name: string) {
    if (!id) {
      throw new Error("ID é obrigatório");
    }
    if (!name) {
      throw new Error("Nome é obrigatório");
    }
    this.id = id;
    this.name = name;
  }

  getId(): string {
    return this.id;
  }

  getName(): string {
    return this.name;
  }
}
```

Esta classe não sabe nada sobre persistência. Toda a lógica (por exemplo, “nome não pode ser vazio”) fica aqui, mas não há menção de colunas ou ORM.

#### Criando a Entidade de Persistência `UserEntity`

```

// infrastructure/persistence/entities/user_entity.ts
import { Entity, PrimaryColumn, Column } from "typeorm";

@Entity("users")
export class UserEntity {
  @PrimaryColumn("uuid")
  id!: string;

  @Column()
  name!: string;
}
```

É assim que o TypeORM cria a tabela `users`. `id` vira coluna primária (uuid), `name` é uma coluna simples. Essa classe é completamente voltada para a camada de persistência, sem validações específicas de negócio.

#### Mappers: Ligando Domínio e Persistência

Entre `User` (domínio) e `UserEntity` (persistência) há a necessidade de conversão. Sem isso, seríamos forçados a misturar anotações ou detalhes de banco na classe de domínio. O “Mapper” é uma classe especializada que faz essas transformações:

```

// infrastructure/persistence/mappers/user_mapper.ts
import { User } from "../../../domain/entities/user";
import { UserEntity } from "../entities/user_entity";

export class UserMapper {
  static toPersistence(domain: User): UserEntity {
    const entity = new UserEntity();
    entity.id = domain.getId();
    entity.name = domain.getName();
    return entity;
  }

  static toDomain(entity: UserEntity): User {
    return new User(entity.id, entity.name);
  }
}
```

Eventualmente, se esse Mapper tivesse lógicas complexas (formatar datas, lidar com arrays, etc.), seria recomendado criar testes específicos. Aqui, é simples o bastante, mas ainda fundamental para evitar acoplamento.

#### Criando o `TypeORMUserRepository`

Por fim, o repositório que o teste requisita. Ele implementa uma interface (`UserRepository`, na camada de domínio) e realiza as operações com o banco. Em TDD, criamos inicialmente uma versão básica e, conforme o teste acusa faltas, refinamos:

```

// infrastructure/repositories/typeorm_user_repository.ts
import { Repository } from "typeorm";
import { User } from "../../domain/entities/user";
import { UserRepository } from "../../domain/repositories/user_repository";
import { UserEntity } from "../persistence/entities/user_entity";
import { UserMapper } from "../persistence/mappers/user_mapper";

export class TypeORMUserRepository implements UserRepository {
  private readonly ormRepository: Repository<UserEntity>;

  constructor(ormRepository: Repository<UserEntity>) {
    this.ormRepository = ormRepository;
  }

  async save(user: User): Promise<void> {
    const entity = UserMapper.toPersistence(user);
    await this.ormRepository.save(entity);
  }

  async findById(id: string): Promise<User | null> {
    const entity = await this.ormRepository.findOne({ where: { id } });
    return entity ? UserMapper.toDomain(entity) : null;
  }
}
```

Assim, ao rodar novamente o teste “deve salvar um novo usuário e recuperá-lo corretamente”, é provável que passe (ou falhe por um detalhe de configuração). Consertamos qualquer erro até tudo ficar verde. Esse ciclo — escrever teste → ver falha → implementar — é a essência do TDD.

#### Relacionamentos One-to-Many e Many-to-One: Exemplo com Booking e Property

Em aplicações de reserva, é típico termos `Property` (propriedade) associada a diversas reservas (`Booking`). Cada reserva relaciona-se a uma única propriedade, configurando o relacionamento **One-to-Many** (do lado de `Property`) e **Many-to-One** (do lado de `Booking`).

##### Teste que Exige a Associação

Para demonstrar como o TDD nos obriga a criar ou ajustar diversos arquivos de uma só vez, vejamos um teste que quer salvar uma reserva (`Booking`) vinculada a uma propriedade (`Property`):

```

// typeorm_booking_repository.test.ts
import { DataSource } from "typeorm";
import { BookingEntity } from "../persistence/entities/booking_entity";
import { PropertyEntity } from "../persistence/entities/property_entity";
import { TypeORMBookingRepository } from "./typeorm_booking_repository";
import { Booking } from "../../domain/entities/booking";
import { Property } from "../../domain/entities/property";

describe("TypeORMBookingRepository", () => {
  let dataSource: DataSource;
  let bookingRepository: TypeORMBookingRepository;

  beforeAll(async () => {
    dataSource = new DataSource({
      type: "sqlite",
      database: ":memory:",
      dropSchema: true,
      entities: [BookingEntity, PropertyEntity],
      synchronize: true,
      logging: false,
    });
    await dataSource.initialize();

    bookingRepository = new TypeORMBookingRepository(
      dataSource.getRepository(BookingEntity)
    );
  });

  afterAll(async () => {
    await dataSource.destroy();
  });

  it("deve salvar um booking vinculado a uma property e recuperar corretamente", async () => {
    // 1. Cria e salva a propertyEntity diretamente no dataSource:
    const propertyRepo = dataSource.getRepository(PropertyEntity);
    const propertyEntity = propertyRepo.create({
      id: "p1",
      name: "Casa de Praia",
      description: "Bela casa",
      maxGuests: 6,
      basePricePerNight: 200,
    });
    await propertyRepo.save(propertyEntity);

    // 2. Constrói a classe de domínio Property:
    const propertyDomain = new Property("p1", "Casa de Praia", "Bela casa", 6, 200);

    // 3. Cria a reserva (Booking) no domínio, associada a propertyDomain.
    const bookingDomain = new Booking("b1", propertyDomain /* user, datas... */);

    // 4. Salva o booking no bookingRepository:
    await bookingRepository.save(bookingDomain);

    // 5. Busca o booking e verifica se a property está mapeada certo:
    const savedBooking = await bookingRepository.findById("b1");
    expect(savedBooking).not.toBeNull();
    expect(savedBooking?.getProperty().getId()).toBe("p1");
  });
});
```

Para satisfazer esse teste, precisaremos:

- **`BookingEntity` e `PropertyEntity`** com as anotações de relacionamento (One-to-Many / Many-to-One).
- **Classes de domínio** (`Booking` e `Property`) que representem a lógica do negócio.
- **Mappers** (`BookingMapper`, `PropertyMapper`), pois cada reserva e propriedade precisam ser convertidas entre domínio e persistência.
- **O repositório** (`TypeORMBookingRepository`), capaz de `save` e `findById`.

Repare como, neste caso, tivemos de criar uma “árvore completa” de dependências para o teste sequer rodar. O TDD não impede que precisemos de vários arquivos simultaneamente, mas orienta que não criemos métodos além do mínimo para passar no teste atual.

##### Entidades de Persistência com Relação

Um exemplo de como `PropertyEntity` e `BookingEntity` podem ficar:

```

// property_entity.ts
import { Entity, PrimaryColumn, Column, OneToMany } from "typeorm";
import { BookingEntity } from "./booking_entity";

@Entity("properties")
export class PropertyEntity {
  @PrimaryColumn("uuid")
  id!: string;

  @Column()
  name!: string;

  @Column()
  description!: string;

  @Column({ name: "max_guests" })
  maxGuests!: number;

  @Column({ name: "base_price_per_night", type: "decimal" })
  basePricePerNight!: number;

  @OneToMany(() => BookingEntity, (booking) => booking.property)
  bookings!: BookingEntity[];
}
```

```

// booking_entity.ts
import { Entity, PrimaryColumn, ManyToOne, JoinColumn, Column } from "typeorm";
import { PropertyEntity } from "./property_entity";

@Entity("bookings")
export class BookingEntity {
  @PrimaryColumn("uuid")
  id!: string;

  @ManyToOne(() => PropertyEntity, (property) => property.bookings, {
    nullable: false,
  })
  @JoinColumn({ name: "property_id" })
  property!: PropertyEntity;

  @Column()
  status!: string;
  // etc...
}
```

##### Classes de Domínio

No domínio, `Property` e `Booking` podem conter regras como disponibilidade, validação de número de hóspedes, status de reserva etc.:

```

// domain/entities/property.ts
import { Booking } from "./booking";

export class Property {
  private readonly id: string;
  private bookings: Booking[] = [];

  constructor(
    id: string,
    name: string,
    description: string,
    maxGuests: number,
    basePricePerNight: number
  ) {
    this.id = id;
    // ... e outras validações
  }

  getId(): string {
    return this.id;
  }

  addBooking(booking: Booking): void {
    this.bookings.push(booking);
  }
}
```

```

// domain/entities/booking.ts
import { Property } from "./property";

export class Booking {
  private readonly id: string;
  private property: Property;
  private status: string;

  constructor(
    id: string,
    property: Property
    // user, datas etc.
  ) {
    this.id = id;
    this.property = property;
    this.status = "CONFIRMED";
    property.addBooking(this);
  }

  getId(): string {
    return this.id;
  }

  getProperty(): Property {
    return this.property;
  }

  getStatus(): string {
    return this.status;
  }

  cancel(): void {
    this.status = "CANCELLED";
  }
}
```

##### Mappers e Repositório

Da mesma forma que com `User`, criamos `PropertyMapper` e `BookingMapper` para converter entre domínio e persistência, e implementamos `TypeORMBookingRepository` para satisfazer o teste. Somente depois de tudo isso criado (ou ajustado) o teste “deve salvar um booking vinculado a uma property” passará. Este é o fluxo TDD em ação, mesmo que, na prática, pareça “muitos arquivos” de uma só vez.

#### Criação de Múltiplos Arquivos Não Quebra o TDD

É comum questionar se o TDD não seria “comprometido” ao termos que criar várias classes ou entidades de uma só vez. Mas essa “explosão” de arquivos ocorre porque o teste de integração precisa de todo um arcabouço para rodar. O conceito essencial do TDD continua:

1. Escrevemos o teste que demonstra o comportamento desejado.
2. Ele falha, indicando o que falta.
3. Criamos ou ajustamos as partes mínimas (repositório, Mapper, entidades etc.) para fazer o teste passar.
4. Se o teste ainda falhar por outro motivo, refinamos mais um passo.

O ponto principal é **não** implementar funcionalidades adicionais que o teste não tenha solicitado. Cada arquivo existe para cobrir a exigência de um teste falho. Caso um teste posterior exija, por exemplo, “não permitir reserva duplicada”, então criaremos a lógica e as validações correspondentes somente nesse momento.

#### Escolha do Banco em Memória, Banco Real ou Testcontainers

Mesmo mantendo a mesma abordagem TDD, a seleção do banco para rodar testes de integração pode variar:

1. **Banco em Memória (SQLite)**

   - Veloz, simples de configurar e descartar.
   - Porém, não reproduz fielmente as características de um PostgreSQL ou MySQL, caso esse seja o banco de produção.
2. **Banco Real em Ambiente de Teste**

   - Mais próximo do ambiente real, mas requer limpar dados (ou recriar o schema) a cada suite de testes.
   - Pode ser mais lento e depende de manter uma instância local.
3. **Testcontainers**

   - Inicia contêineres Docker para bancos reais (PostgreSQL, MySQL etc.) de forma isolada.
   - Combina realismo com a conveniência de descartar o ambiente ao final dos testes, mas demanda um pouco mais de setup.

O TDD segue intacto em qualquer desses cenários. A diferença é só no bloco de `beforeAll` ou `beforeEach`, onde ajustamos como o banco é levantado e destruído. No caso do SQLite em memória, é tudo mais simples, mas pode não capturar peculiaridades do banco real (tipos específicos, funções, índices etc.). Já usando testcontainers, obtemos alta fidelidade ao ambiente de produção, mas com maior custo de inicialização.

---

← [Verificando se todos os testes passam](../m05-testando-repositorio/f410-m05-a11-verificando-se-todos-os-testes-passam.md) · [Preparando testes E2E](../m06-testes-end-to-end/f410-m06-a01-preparando-testes-e2e.md) →
