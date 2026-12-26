async def get_user(pool, user_id):
    async with pool.acquire() as conn:
        return await conn.fetchrow("select * from users where telegram_id=$1", user_id)


async def add_user(pool, user_id, name, city):
    async with pool.acquire() as conn:
        await conn.execute(
            "insert into users(telegram_id,name,city) values($1,$2,$3)",
            user_id,
            name,
            city,
        )


async def get_profile(pool, user_id):
    async with pool.acquire() as conn:
        return await conn.fetchrow(
            """
            select users.name,users.city,count(signups.id) as signups,
            coalesce(sum(signups.places*workshops.price),0) as spent
            from users left join signups on signups.user_id=users.telegram_id and signups.status!='canceled'
            left join workshops on workshops.id=signups.workshop_id
            where users.telegram_id=$1
            group by users.telegram_id
        """,
            user_id,
        )
