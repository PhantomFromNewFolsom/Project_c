from data.db_session import global_init
from data.markets import Market
from data import db_session

global_init(f'db/novito.db')
db_sess = db_session.create_session()

market = db_sess.query(Market).filter(Market.id == 2).first()
print(market.category_id, market.category.name)
