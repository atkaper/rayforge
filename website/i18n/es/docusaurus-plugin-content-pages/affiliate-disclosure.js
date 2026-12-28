import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="Divulgación de afiliados"
      description="Cómo funcionan los enlaces de afiliados en rayforge.org."
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>Divulgación de afiliados</h1>
        <p>
          Algunos enlaces de productos en rayforge.org, especialmente en la
          página de <Link to="/resources/devices">Dispositivos</Link> y en las
          publicaciones del blog, son enlaces de afiliados. Si compras una
          máquina o un producto a través de uno de estos enlaces, podemos
          recibir una pequeña comisión del vendedor. El precio que pagas es el
          mismo.
        </p>
        <p>
          Las comisiones de afiliados ayudan a financiar el desarrollo continuo
          de Rayforge y a mantenerlo gratuito y de código abierto. No influyen
          en los dispositivos que recomendamos ni en cómo los describimos.
        </p>
        <p>
          Si tienes alguna pregunta sobre un enlace específico, contacta con{' '}
          <a href="mailto:sam@barebaric.com">sam@barebaric.com</a>.
        </p>
      </main>
    </Layout>
  );
}
