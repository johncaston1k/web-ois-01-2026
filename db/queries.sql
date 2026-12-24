-- 1. Внешнее соединение оставляет в списке клубы без публикаций.
SELECT c.name, count(e.id) AS published
FROM clubs c LEFT JOIN events e ON e.club_id = c.id AND e.status = 'published'
GROUP BY c.id ORDER BY published DESC, c.name;

-- 2. Список клубов каждого организатора в алфавитном порядке.
SELECT u.full_name, string_agg(c.name, ', ' ORDER BY c.name COLLATE "C") AS clubs
FROM users u LEFT JOIN club_organizers co ON co.user_id = u.id
LEFT JOIN clubs c ON c.id = co.club_id
WHERE u.role = 'organizer'
GROUP BY u.id ORDER BY u.full_name;

-- 3. Не менее двух активных записей.
SELECT u.full_name, count(*) AS count
FROM users u JOIN registrations r ON r.user_id = u.id
WHERE r.status = 'active'
GROUP BY u.id HAVING count(*) >= 2 ORDER BY u.full_name;

-- 4. Считаем только часть интервала внутри ноября по Томску.
WITH period AS (
    SELECT timestamptz '2026-11-01 00:00+07' AS lo, timestamptz '2026-12-01 00:00+07' AS hi
)
SELECT r.name, round(coalesce(sum(extract(epoch FROM
       (least(e.ends_at, hi) - greatest(e.starts_at, lo)))) FILTER (WHERE e.id IS NOT NULL), 0) / 3600, 2) AS hours
FROM rooms r CROSS JOIN period
LEFT JOIN events e ON e.room_id = r.id AND e.status IN ('published','pending')
                  AND e.starts_at < hi AND e.ends_at > lo
GROUP BY r.id ORDER BY hours DESC, r.name;

-- 5. Мероприятия с тегом IT в порядке начала.
SELECT e.title, e.starts_at FROM events e
JOIN event_tags et ON et.event_id = e.id JOIN tags t ON t.id = et.tag_id
WHERE t.name = 'IT' ORDER BY e.starts_at;
