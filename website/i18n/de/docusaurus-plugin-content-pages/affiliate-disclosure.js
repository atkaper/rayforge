import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="Affiliate-Offenlegung"
      description="Wie Affiliate-Links auf rayforge.org funktionieren."
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>Affiliate-Offenlegung</h1>
        <p>
          Einige Produktlinks auf rayforge.org – besonders auf der{' '}
          <Link to="/resources/devices">Geräte</Link>-Seite und in Blogbeiträgen
          – sind Affiliate-Links. Wenn du eine Maschine oder ein Produkt über
          einen dieser Links kaufst, erhalten wir möglicherweise eine kleine
          Provision vom Verkäufer. Der Preis, den du zahlst, bleibt gleich.
        </p>
        <p>
          Affiliate-Provisionen finanzieren die Weiterentwicklung von Rayforge
          und halten die Software kostenlos und quelloffen. Sie beeinflussen
          nicht, welche Geräte wir empfehlen oder wie wir sie beschreiben.
        </p>
        <p>
          Wenn du eine Frage zu einem bestimmten Link hast, wende dich an{' '}
          <a href="mailto:sam@barebaric.com">sam@barebaric.com</a>.
        </p>
      </main>
    </Layout>
  );
}
