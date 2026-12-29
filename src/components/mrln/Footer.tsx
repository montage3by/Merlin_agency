import Link from "next/link";
import { BRAND, CONTACTS } from "@/lib/mrln-content";
import { LeadForm } from "./LeadForm";

export function Footer() {
  return (
    <footer id="contact">
      <div className="wrap">
        <div className="foot">
          <LeadForm />
          <div>
            <p className="cap">
              Связки,
              <br />
              которые
              <br />
              <em>продают.</em>
            </p>
            <div className="cols">
              <div>
                <h4>Написать</h4>
                <a href={CONTACTS.telegram.href}>{CONTACTS.telegram.label}</a>
                <a href={CONTACTS.whatsapp.href}>{CONTACTS.whatsapp.label}</a>
                <span>{CONTACTS.phone}</span>
                <span>{CONTACTS.email}</span>
              </div>
              <div>
                <h4>Разделы</h4>
                <Link href="/#cases">Кейсы</Link>
                <Link href="/#services">Услуги</Link>
                <Link href="/#approach">Подход</Link>
                <Link href="/#audit">Аудит</Link>
              </div>
              <div>
                <h4>Где мы</h4>
                <span>Батуми, Грузия</span>
                <span>Работаем удалённо</span>
                <span>RU · EN · GE</span>
              </div>
            </div>
          </div>
        </div>
        <div className="legal">
          <span>© {new Date().getFullYear()} {BRAND}</span>
          <span>Политика конфиденциальности</span>
        </div>
      </div>
    </footer>
  );
}
