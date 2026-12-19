CREATE TABLE refunds (id BIGSERIAL PRIMARY KEY, invoice_id BIGINT NOT NULL REFERENCES invoices(id), reason TEXT NOT NULL, created_at TIMESTAMP NOT NULL DEFAULT now());
CREATE INDEX ix_refunds_invoice ON refunds(invoice_id);
