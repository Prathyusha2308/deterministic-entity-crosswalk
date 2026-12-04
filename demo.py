import sqlite3

with sqlite3.connect(":memory:") as db:
    db.executescript("""
    create table incoming(source_id text primary key, normalized_key text);
    create table master(entity_id text primary key, normalized_key text);
    insert into incoming values ('S1','A'),('S2','B'),('S3','C'),('S4',null);
    insert into master values ('M1','A'),('M2','B'),('M3','B');
    """)
    rows = db.execute("""
    select i.source_id, case when count(m.entity_id)=1 then min(m.entity_id) end,
      case count(m.entity_id) when 0 then 'unmatched'
      when 1 then 'matched' else 'ambiguous' end
    from incoming i left join master m on m.normalized_key=i.normalized_key
    group by i.source_id order by i.source_id
    """).fetchall()
    assert rows == [('S1','M1','matched'),('S2',None,'ambiguous'),
                    ('S3',None,'unmatched'),('S4',None,'unmatched')]
    for row in rows:
        print(*row, sep=" | ")
