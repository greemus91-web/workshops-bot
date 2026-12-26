async def get_topics(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select topics.id,topics.title,count(workshops.id) as count
            from topics left join workshops on workshops.topic_id=topics.id
            group by topics.id order by topics.title
        """)


async def get_workshops(pool, topic_id):
    async with pool.acquire() as conn:
        return await conn.fetch(
            "select id,title,price from workshops where topic_id=$1 order by title",
            topic_id,
        )


async def get_workshop_card(pool, workshop_id):
    async with pool.acquire() as conn:
        return await conn.fetchrow(
            """
            select workshops.id,workshops.title,workshops.price,topics.title as topic,
            avg(ratings.stars) as average,count(ratings.stars) as rating_count
            from workshops join topics on topics.id=workshops.topic_id
            left join ratings on ratings.workshop_id=workshops.id
            where workshops.id=$1 group by workshops.id,topics.title
        """,
            workshop_id,
        )
