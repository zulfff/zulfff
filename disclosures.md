# Security research

## CVE-2026-104255

<p>
  <samp>liboqs · medium · advisory</samp><br/>
  <b>LM-OTS key reuse and signature forgery in LMS stateful signing</b><br/>
  Fail-open lock handling in LMS stateful signing allows LM-OTS key reuse. Tracked as advisory <code>GHSA-xv6c-h66p-6mfq</code>; no NVD record yet, so it is not counted in the verified set.<br/>
  <sub><code>cwe-787</code> <code>published 6 oct 2026</code> <code>patched 0.17.0</code> · <a href="https://github.com/open-quantum-safe/liboqs/security/advisories/GHSA-xv6c-h66p-6mfq">advisory ↗</a></sub>
</p>

## CVE-2026-6325

<p>
  <samp>wolfssl · 7.5 high · attribution pending</samp><br/>
  <b>Out-of-bounds write in SetSuitesHashSigAlgo</b><br/>
  An oversized signature algorithms list writes past the destination buffer. NVD records 7.5 high while the CNA records 2.0 low, and attribution to this profile is still unconfirmed — so it stays out of the verified count.<br/>
  <sub><code>cwe-787</code> <code>published 25 jun 2026</code> · <a href="https://github.com/wolfSSL/wolfssl/pull/10204">patch ↗</a></sub>
</p>

## CVE-2026-44518

<p>
  <samp>liboqs · 5.3 medium · fixed 0.16.0</samp><br/>
  <b>XMSS buffer overread</b><br/>
  XMSS and XMSS^MT verification fail to validate the caller-supplied signature length. A short buffer causes an out-of-bounds read whose bytes are consumed internally as hash input, with denial of service if the read crosses an unmapped page.<br/>
  <sub><code>cwe-125</code> <code>cwe-20</code> <code>published 29 may 2026</code> · <a href="https://nvd.nist.gov/vuln/detail/CVE-2026-44518">record ↗</a> <a href="https://github.com/open-quantum-safe/liboqs/security/advisories/GHSA-wf7v-fhxj-73m2">advisory ↗</a></sub>
</p>

## CVE-2026-5188

<p>
  <samp>wolfssl · 8.1 high · patched</samp><br/>
  <b>Integer underflow in X.509 Subject Alternative Name parsing</b><br/>
  A malformed Subject Alternative Name entry can declare a length larger than its enclosing sequence, wrapping the internal counter. Limited to configurations using the original ASN.1 parser, which is disabled by default.<br/>
  <sub><code>cwe-191</code> <code>cvss 3.1 8.1 high (nvd)</code> <code>cvss 4.0 2.3 low (cna)</code> <code>published 10 apr 2026</code> · <a href="https://github.com/wolfSSL/wolfssl/pull/10024">patch ↗</a></sub>
</p>

## CVE-2026-3229

<p>
  <samp>wolfssl · 5.5 medium · patched</samp><br/>
  <b>Integer overflow in certificate chain allocation</b><br/>
  An integer overflow in <code>wolfssl_add_to_chain</code> writes certificate data past an undersized buffer and corrupts the heap. Not directly remote — exploitation needs the certificate-loading context to be compromised first.<br/>
  <sub><code>cwe-122</code> <code>cvss 3.1 5.5 medium (nvd)</code> <code>cvss 4.0 1.2 low (cna)</code> <code>published 19 mar 2026</code> · <a href="https://github.com/wolfSSL/wolfssl/pull/9827">patch ↗</a></sub>
</p>
