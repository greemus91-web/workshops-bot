async def top_three(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select workshops.title,sum(signups.places) as places
            from workshops join signups on signups.workshop_id=workshops.id
            where signups.status!='canceled'
            group by workshops.id order by places desc,workshops.title limit 3
        """)


async def no_signups(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select workshops.title,topics.title as topic
            from workshops join topics on topics.id=workshops.topic_id
            where not exists(select 1 from signups 
                where signups.workshop_id=workshops.id and signups.status!='canceled')
            order by workshops.title
        """)


async def expensive(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select workshops.title,workshops.price,topics.title as topic
            from workshops join topics on topics.id=workshops.topic_id
            where workshops.price>(select avg(w2.price) 
                from workshops w2 where w2.topic_id=workshops.topic_id)
            order by workshops.price desc,workshops.title
        """)


async def best_clients(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select users.name,sum(signups.places*workshops.price) as spent
            from users join signups on signups.user_id=users.telegram_id
            join workshops on workshops.id=signups.workshop_id
            where signups.status!='canceled'
            group by users.telegram_id,users.name
            having sum(signups.places*workshops.price)>(
                select avg(client_totals.spent) from(
                    select signups.user_id,sum(signups.places*workshops.price) as spent
                    from signups join workshops on workshops.id=signups.workshop_id
                    where signups.status!='canceled'
                    group by signups.user_id
                ) as client_totals
            )
            order by spent desc,users.name
        """)
