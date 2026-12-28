import sqlite3, random, time
SCHEMA='sales(id INTEGER, region TEXT, category TEXT, month TEXT, units INTEGER, revenue REAL)'
PRESETS={'Revenue by region':'SELECT region, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY region ORDER BY revenue DESC','Monthly revenue':'SELECT month, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY month ORDER BY month','Top categories':'SELECT category, SUM(units) AS units FROM sales GROUP BY category ORDER BY units DESC','Total revenue':'SELECT ROUND(SUM(revenue),2) AS revenue FROM sales','Number of records':'SELECT COUNT(*) AS records FROM sales'}
def database():
    c=sqlite3.connect(':memory:');c.execute('CREATE TABLE '+SCHEMA);r=random.Random(42)
    rows=[]
    for i in range(240):
        units=r.randint(2,80);rows.append((i+1,['South','North','West','East'][i%4],['Electronics','Home','Clothing'][i%3],f'2026-{i%12+1:02}',units,units*r.randint(100,700)))
    c.executemany('INSERT INTO sales VALUES (?,?,?,?,?,?)',rows);c.commit();c.execute('PRAGMA query_only=ON');return c

def run(sql):
    sql=sql.strip();
    if not sql or len(sql)>4000 or not sql.lower().startswith(('select ','with ')):raise ValueError('Only SELECT queries are allowed.')
    c=database(); deadline=time.monotonic()+1
    functions={'sum','avg','count','min','max','round','lower','upper','coalesce','abs','length','substr','like','total','strftime','date','ifnull'}
    def guard(action,a,b,db,src):
        if action==sqlite3.SQLITE_SELECT:return sqlite3.SQLITE_OK
        if action==sqlite3.SQLITE_READ and a=='sales':return sqlite3.SQLITE_OK
        if action==sqlite3.SQLITE_FUNCTION and (b or '').lower() in functions:return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY
    c.set_authorizer(guard);c.set_progress_handler(lambda: int(time.monotonic()>deadline),1000)
    try:
        cur=c.execute(sql);return [x[0] for x in cur.description],cur.fetchmany(501)
    finally:c.close()
