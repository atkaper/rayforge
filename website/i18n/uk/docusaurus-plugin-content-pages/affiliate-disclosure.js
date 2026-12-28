import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="Розкриття партнерських посилань"
      description="Як працюють партнерські посилання на rayforge.org."
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>Розкриття партнерських посилань</h1>
        <p>
          Деякі посилання на продукти на rayforge.org — особливо на сторінці{' '}
          <Link to="/resources/devices">Пристрої</Link> та в публікаціях блогу —
          є партнерськими посиланнями. Якщо ви купуєте машину або продукт за
          одним із цих посилань, ми можемо отримати невелику комісію від
          продавця. Ціна, яку ви платите, не змінюється.
        </p>
        <p>
          Партнерські комісії допомагають фінансувати подальший розвиток
          Rayforge та підтримувати його безкоштовним і з відкритим кодом. Вони
          не впливають на те, які пристрої ми рекомендуємо або як їх описуємо.
        </p>
        <p>
          Якщо у вас є запитання щодо конкретного посилання, напишіть на{' '}
          <a href="mailto:sam@barebaric.com">sam@barebaric.com</a>.
        </p>
      </main>
    </Layout>
  );
}
