CREATE FUNCTION check_user_phone ()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.phone IS NOT NULL AND NEW.phone !~ '^8[\d]{10}$' THEN
        RAISE EXCEPTION 'Невалидный номер телефона: %', NEW.phone;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigg_user_phone_check
BEFORE INSERT OR UPDATE ON users
FOR EACH ROW EXECUTE FUNCTION check_user_phone();

--

CREATE FUNCTION prevent_delete_user_w_projects ()
RETURNS TRIGGER AS $$
BEGIN
    IF EXISTS (SELECT 1 FROM files WHERE user_id = OLD.id) THEN
        RAISE EXCEPTION 'Запрещено удалять пользователей с проектами: %', OLD.id;
    END IF;
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigg_prevent_delete_user_w_projects
BEFORE DELETE ON users
FOR EACH ROW EXECUTE FUNCTION prevent_delete_user_w_projects();

--

CREATE OR REPLACE FUNCTION check_cheque_success()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.status = 'SUCCESS' AND NEW.ofd_url IS NULL THEN
        RAISE EXCEPTION 'Статус SUCCESS требует ofd_url NOT NULL';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigg_cheque_success_check
BEFORE INSERT OR UPDATE ON cheques
FOR EACH ROW EXECUTE FUNCTION check_cheque_success();