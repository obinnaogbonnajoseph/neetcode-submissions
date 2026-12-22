-- Write your query below
SELECT 
    t.team_id, 
    t.team_name,
    COALESCE(SUM(
        CASE
            WHEN m.host_goals > m.guest_goals AND m.host_team = t.team_id THEN 3
            WHEN m.guest_goals > m.host_goals AND m.guest_team = t.team_id THEN 3
            WHEN m.guest_goals = m.host_goals THEN 1
            ELSE 0
        END
    ), 0) AS num_points
    FROM teams t
    LEFT JOIN matches m ON m.host_team = t.team_id OR m.guest_team = t.team_id
    GROUP BY t.team_id, t.team_name
    ORDER BY num_points DESC, t.team_id ASC;