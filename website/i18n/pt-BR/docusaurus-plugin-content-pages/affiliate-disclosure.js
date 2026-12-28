import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="Divulgação de afiliados"
      description="Como os links de afiliados funcionam no rayforge.org."
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>Divulgação de afiliados</h1>
        <p>
          Alguns links de produtos no rayforge.org — especialmente na página de{' '}
          <Link to="/resources/devices">Dispositivos</Link> e nas postagens do
          blog — são links de afiliados. Se você comprar uma máquina ou um
          produto por meio de um desses links, poderemos receber uma pequena
          comissão do vendedor. O preço que você paga é o mesmo.
        </p>
        <p>
          As comissões de afiliados ajudam a financiar o desenvolvimento
          contínuo do Rayforge e a mantê-lo gratuito e de código aberto. Elas
          não influenciam quais dispositivos recomendamos ou como os
          descrevemos.
        </p>
        <p>
          Se você tiver alguma dúvida sobre um link específico, entre em contato
          com <a href="mailto:sam@barebaric.com">sam@barebaric.com</a>.
        </p>
      </main>
    </Layout>
  );
}
