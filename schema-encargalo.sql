-- Encárgalo : commandes, reçus de virement (effacés après validation) et journal d'événements.
-- Ces tables sont aussi créées automatiquement par functions/encargalo/api/[[path]].js au premier appel.
CREATE TABLE IF NOT EXISTS enc_orders (
  seq INTEGER PRIMARY KEY, number TEXT NOT NULL UNIQUE, akey TEXT NOT NULL, lang TEXT NOT NULL DEFAULT 'es',
  name TEXT NOT NULL, whatsapp TEXT NOT NULL, email TEXT NOT NULL DEFAULT '',
  link TEXT NOT NULL DEFAULT '', notes TEXT NOT NULL DEFAULT '', price REAL NOT NULL, qty INTEGER NOT NULL, lb REAL NOT NULL, lbs INTEGER NOT NULL,
  delivery TEXT NOT NULL, address TEXT NOT NULL DEFAULT '',
  goods_rd INTEGER NOT NULL, courier_rd INTEGER NOT NULL, fee_rd INTEGER NOT NULL, delivery_rd INTEGER NOT NULL, total INTEGER NOT NULL, estimate INTEGER NOT NULL, over INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'received', confirmed_at TEXT, paid_at TEXT,
  pay_method TEXT NOT NULL DEFAULT '', pay_ref TEXT NOT NULL DEFAULT '', pay_usd TEXT NOT NULL DEFAULT '', receipt_at TEXT,
  tracking TEXT NOT NULL DEFAULT '', admin_note TEXT NOT NULL DEFAULT '', client_msg TEXT NOT NULL DEFAULT '',
  history TEXT NOT NULL DEFAULT '[]', created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS enc_receipts (number TEXT PRIMARY KEY, mime TEXT NOT NULL, b64 TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS enc_events (id INTEGER PRIMARY KEY, at TEXT NOT NULL, number TEXT NOT NULL, kind TEXT NOT NULL, detail TEXT NOT NULL DEFAULT '');
CREATE INDEX IF NOT EXISTS enc_ev_at ON enc_events (at);
CREATE INDEX IF NOT EXISTS enc_ord_status ON enc_orders (status, created_at);
