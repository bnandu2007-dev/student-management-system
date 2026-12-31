-- Oracle SQL / PL/SQL version of the result system
CREATE TABLE students (
  roll   VARCHAR2(15) PRIMARY KEY,
  name   VARCHAR2(50) NOT NULL,
  python NUMBER(3) CHECK (python BETWEEN 0 AND 100),
  c      NUMBER(3) CHECK (c BETWEEN 0 AND 100),
  sql_m  NUMBER(3) CHECK (sql_m BETWEEN 0 AND 100)
);

CREATE OR REPLACE FUNCTION get_grade(p_avg NUMBER) RETURN VARCHAR2 IS
BEGIN
  RETURN CASE WHEN p_avg >= 75 THEN 'A'
              WHEN p_avg >= 60 THEN 'B'
              WHEN p_avg >= 40 THEN 'C'
              ELSE 'F' END;
END;
/

INSERT INTO students VALUES ('S001', 'Sample Student', 80, 70, 90);

SET SERVEROUTPUT ON
BEGIN
  FOR s IN (SELECT name, (python + c + sql_m) / 3 AS avg_m FROM students) LOOP
    DBMS_OUTPUT.PUT_LINE(s.name || ' : ' || get_grade(s.avg_m));
  END LOOP;
END;
/
