import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="联盟链接披露"
      description="说明 rayforge.org 上的联盟链接如何运作。"
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>联盟链接披露</h1>
        <p>
          rayforge.org 上的某些产品链接属于联盟链接，尤其是
          <Link to="/resources/devices">设备</Link>
          页面和博客文章中的链接。如果您通过这些链接购买机器或产品，我们可能会从卖家处获得少量佣金。您支付的价格保持不变。
        </p>
        <p>
          联盟佣金有助于资助 Rayforge
          的持续开发，并使其保持免费和开源。这些佣金不会影响我们推荐的设备，也不会影响我们对设备的描述。
        </p>
        <p>
          如果您对特定链接有疑问，请联系{' '}
          <a href="mailto:sam@barebaric.com">sam@barebaric.com</a>。
        </p>
      </main>
    </Layout>
  );
}
