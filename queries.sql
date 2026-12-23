SELECT COUNT(*) AS reviewed_items,
       SUM(CASE WHEN annotator_a = annotator_b THEN 1 ELSE 0 END) AS agreements,
       SUM(CASE WHEN annotator_a <> annotator_b THEN 1 ELSE 0 END) AS disagreements
FROM labels;

SELECT item_id, annotator_a, annotator_b
FROM labels
WHERE annotator_a <> annotator_b;
