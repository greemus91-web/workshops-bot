async def create_tables(pool):
    async with pool.acquire() as conn:
        await conn.execute("""
            create table if not exists users(
                telegram_id bigint primary key,
                name varchar(50) not null,
                city varchar(50) not null
            );
            create table if not exists topics(
                id serial primary key,
                title varchar(50) not null unique
            );
            create table if not exists workshops(
                id serial primary key,
                topic_id integer not null references topics(id),
                title varchar(50) not null,
                price integer not null check(price>0)
            );
            create table if not exists signups(
                id serial primary key,
                user_id bigint not null references users(telegram_id),
                workshop_id integer not null references workshops(id),
                places integer not null check(places between 1 and 8),
                status varchar(10) not null default 'new' check(status in ('new','done','canceled'))
            );
            create table if not exists ratings(
                user_id bigint not null references users(telegram_id),
                workshop_id integer not null references workshops(id),
                stars integer not null check(stars between 1 and 5),
                primary key(user_id,workshop_id)
            );
        """)
