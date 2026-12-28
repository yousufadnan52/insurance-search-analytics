-- One row per source URL. A section missing both fields counts once.
SELECT url, COUNT(*) AS sections,
       SUM(heading = '') AS blank_headings,
       SUM(body = '') AS blank_bodies,
       SUM(heading = '' OR body = '') AS incomplete,
       GROUP_CONCAT(NULLIF(heading, ''), ' | ') AS headings
FROM sections
GROUP BY url
ORDER BY sections DESC, url;
