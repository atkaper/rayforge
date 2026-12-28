import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function AffiliateDisclosurePage() {
  return (
    <Layout
      title="एफ़िलिएट लिंक प्रकटीकरण"
      description="rayforge.org पर एफ़िलिएट लिंक कैसे काम करते हैं।"
    >
      <main className="container margin-vert--lg" style={{ maxWidth: '48rem' }}>
        <h1>एफ़िलिएट लिंक प्रकटीकरण</h1>
        <p>
          rayforge.org पर कुछ उत्पाद लिंक — विशेष रूप से{' '}
          <Link to="/resources/devices">डिवाइस</Link> पृष्ठ और ब्लॉग पोस्ट में —
          एफ़िलिएट लिंक हैं। यदि आप इनमें से किसी लिंक के माध्यम से कोई मशीन या उत्पाद खरीदते
          हैं, तो हमें विक्रेता से एक छोटा कमीशन मिल सकता है। आपके द्वारा चुकाया गया मूल्य
          वही रहता है।
        </p>
        <p>
          एफ़िलिएट कमीशन Rayforge के चल रहे विकास को फंड करने और इसे मुफ़्त व ओपन सोर्स
          बनाए रखने में मदद करते हैं। हम किन डिवाइस की अनुशंसा करते हैं या उनका वर्णन कैसे करते
          हैं, इस पर उनका कोई प्रभाव नहीं पड़ता।
        </p>
        <p>
          यदि आपके पास किसी विशिष्ट लिंक के बारे में प्रश्न है, तो{' '}
          <a href="mailto:sam@barebaric.com">sam@barebaric.com</a> पर संपर्क करें।
        </p>
      </main>
    </Layout>
  );
}
