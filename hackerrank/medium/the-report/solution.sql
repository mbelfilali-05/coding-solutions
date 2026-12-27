/*
Enter your query here.
*/
SELECT IF (g.Grade < 8, NULL, s.Name) , g.Grade, s.Marks
FROM Students s
INNER JOIN Grades g 
    ON s.Marks BETWEEN g.Min_Mark AND g.Max_Mark
ORDER BY 
    g.Grade DESC,
    IF(g.Grade >= 8, s.Name, NULL) ASC,
    IF(g.Grade < 8, s.Marks, NULL) ASC;
;
