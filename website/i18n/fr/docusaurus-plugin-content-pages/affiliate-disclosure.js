import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="Divulgation des liens d'affiliation"
      description="Comment fonctionnent les liens d'affiliation sur rayforge.org."
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>Divulgation des liens d'affiliation</h1>
        <p>
          Certains liens de produits sur rayforge.org, en particulier sur la
          page <Link to="/resources/devices">Appareils</Link> et dans les
          articles de blog, sont des liens d'affiliation. Si vous achetez une
          machine ou un produit via l'un de ces liens, nous pouvons percevoir
          une petite commission de la part du vendeur. Le prix que vous payez
          reste le même.
        </p>
        <p>
          Les commissions d'affiliation contribuent à financer le développement
          continu de Rayforge et à le maintenir gratuit et open source. Elles
          n'influencent pas les appareils que nous recommandons ni la manière
          dont nous les décrivons.
        </p>
        <p>
          Pour toute question concernant un lien spécifique, vous pouvez
          contacter <a href="mailto:sam@barebaric.com">sam@barebaric.com</a>.
        </p>
      </main>
    </Layout>
  );
}
