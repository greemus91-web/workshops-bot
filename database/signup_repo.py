async def add_signup(pool, user_id, workshop_id, places):
    async with pool.acquire() as conn:
        return await conn.fetchval(
            "INSERT INTO signups (user_id, workshop_id, places) "
            "VALUES ($1, $2, $3) "
            "RETURNING id",
            user_id,
            workshop_id,
            places,
        )

async def get_user_signups(pool, user_id):
    async with pool.acquire() as conn:
        return await conn.fetch(
            "SELECT signups.id, workshops.title, signups.places, "
            "signups.places * workshops.price AS total, signups.status "
            "FROM signups JOIN workshops ON workshops.id = signups.workshop_id "
            "WHERE signups.user_id = $1 ORDER BY signups.id DESC",
            user_id,
        )

async def cancel_signup(pool, signup_id, user_id):
    async with pool.acquire() as conn:
        return await conn.execute(
            "UPDATE signups SET status = 'canceled' "
            "WHERE id = $1 AND user_id = $2 AND status = 'new'",
            signup_id,
            user_id,
        )


async def save_rating(pool, user_id, workshop_id, stars):
    async with pool.acquire() as conn:
        return await conn.fetchval(
            "INSERT INTO ratings (user_id, workshop_id, stars) "
            "SELECT $1, $2, $3 WHERE EXISTS ("
            "SELECT 1 FROM signups WHERE user_id = $1 "
            "AND workshop_id = $2 AND status IN ('new', 'done')"
            ") "
            "ON CONFLICT (user_id, workshop_id) "
            "DO UPDATE SET stars = excluded.stars "
            "RETURNING stars",
            user_id,
            workshop_id,
            stars,
        )