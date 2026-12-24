"""Обновление мест для всех источников изменений."""
from alembic import op

revision = "8100abcd1234"
down_revision = "7222c5e25ea9"


def upgrade():
    op.execute("""
    CREATE FUNCTION send_seats(eid bigint) RETURNS void LANGUAGE plpgsql AS $$
    DECLARE
        item events%ROWTYPE;
        available int;
    BEGIN
        SELECT * INTO item FROM events WHERE id = eid FOR UPDATE;
        IF NOT FOUND THEN RETURN; END IF;
        available := 0;
        IF item.status = 'published' THEN
            SELECT item.capacity - count(*) INTO available
            FROM registrations WHERE event_id = eid AND status = 'active';
        END IF;
        PERFORM pg_notify('seats', json_build_object(
            'event_id', eid, 'status', item.status, 'free_seats', available,
            'capacity', item.capacity)::text);
    END $$""")
    op.execute("""
    CREATE FUNCTION on_seats_change() RETURNS trigger LANGUAGE plpgsql AS $$
    BEGIN
        IF TG_TABLE_NAME = 'events' THEN
            IF TG_OP = 'DELETE' THEN
                PERFORM pg_notify('seats', json_build_object(
                    'event_id', OLD.id, 'status', 'cancelled', 'free_seats', 0)::text);
            ELSIF NEW.status <> 'pending' OR TG_OP = 'UPDATE' THEN
                PERFORM send_seats(NEW.id);
            END IF;
        ELSE
            IF TG_OP = 'DELETE' THEN
                PERFORM send_seats(OLD.event_id);
            ELSE
                IF TG_OP = 'UPDATE' AND NEW.event_id IS DISTINCT FROM OLD.event_id THEN
                    PERFORM send_seats(OLD.event_id);
                END IF;
                PERFORM send_seats(NEW.event_id);
            END IF;
        END IF;
        RETURN NULL;
    END $$""")
    op.execute("""CREATE TRIGGER events_seats AFTER INSERT OR UPDATE OF capacity,status OR DELETE
                  ON events FOR EACH ROW EXECUTE FUNCTION on_seats_change()""")
    op.execute("""CREATE TRIGGER registration_seats AFTER INSERT OR UPDATE OF status,event_id OR DELETE
                  ON registrations FOR EACH ROW EXECUTE FUNCTION on_seats_change()""")


def downgrade():
    op.execute("DROP TRIGGER registration_seats ON registrations")
    op.execute("DROP TRIGGER events_seats ON events")
    op.execute("DROP FUNCTION on_seats_change()")
    op.execute("DROP FUNCTION send_seats(bigint)")
