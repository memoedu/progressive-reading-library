# What does Okta do?

Okta is an enterprise-focused identity provider: they take care of managing usernames, passwords, and permissions.

## The TL;DR

Okta is an enterprise-focused identity provider: they take care of managing usernames, passwords, and permissions so you can focus on your apps. 

-   If you’ve ever used “sign in with Google” to log into an app, you’ve used **Single Sign On** (SSO) - a way to outsource identity to third-party providers
-   When you build SSO into your app, you use **Identity Providers** (IdPs) like Google or Okta to take care of the actual [authentication](https://technically.dev/universe/authentication)
-   Beyond just basic authentication, Okta also helps with provisioning user accounts, mobile device management, and directory sync
-   Enterprises (really big companies) have **tight security requirements** – they’re often not allowed to sign contracts with vendors that don’t support SSO

Okta's share price has fluctuated since their 2017 IPO, reaching highs of around $270 in 2021 before settling lower. As more enterprises move to cloud apps, Okta continues to [grow revenue 20%+ YoY](https://www.marketwatch.com/investing/stock/okta/financials).

## Single Sign On and IdPs

Every app you use requires authentication – you have an account, and every now and then you need to prove that you are who you say you are, so you can use that account. The most popular method of _implementing_ that is username and password, stored on company [servers](https://technically.dev/universe/server). But for reasons that are obvious to anyone sharing a Netflix account, this auth method is _not_ ideal: you need a different username/password for _every service you use_, and passwords are very hackable. 

In other words, most apps work with a **decentralized identity model**:

-   Each app has its own [database](https://technically.dev/universe/database) of usernames and passwords implemented differently
-   Adding security features like multi factor authentication requires custom work

The problem with this model is, well, that’s it’s decentralized - every company needs to re-invent the wheel and implement security features independently. 

#### ⛓️ Related concepts

This, by the way, is where companies like [Auth0](https://auth0.com/) make their money - they provide tooling that helps companies build authentication in house.

**Single Sign On** solves this problem by letting companies outsource their authentication to a third party, like Google or Okta. When you’re trying to log into the New York Times and click “sign in with Google,” the NYT is using Google as an outsourced identity provider: you log in with your Google login, and that proves that you are who you say you are. The whole process of checking your username/password against what exists in the database happens on _Google’s servers_, not the NYT’s. 

![new york times](<media/3f85727aaeb9e26814aaf665348c5201c69473a5-1498x1550.png>)

To understand the basics of SSO, you need to know the terminology for both sides of the ecosystem:

-   **Service Provider** (SP) – the app you’re building that needs authentication. In our example, the New York Times.
-   **Identity Provider** (IdP) – the service your app is using for outsourced authentication. In our example, Google (more accurately, GSuite). 

When a user attempts to log into the New York Times site (our SP) with SSO, the NYT site redirects them to Google’s servers (our IdP) to authenticate. If the user successfully signs on with Google, Google sends a message back to the NYT site saying “hey, all’s good, let this guy in.” If this sounds simple, it’s because it is! The hard part is in actually implementing this stuff, but thankfully that’s not your job (yet). 

![regular auth vs](<media/e100f2059ab055dd0e4d270e0ca4b2c5d4130aa8-1688x1287.jpg>)

## What Okta actually does

Okta is an identity provider, so they’re one of the companies that other companies outsource their identification to. The easiest way to understand this is through the perspective of the user: let’s imagine today is your first day working at FedEx corporate ([an Okta customer](https://www.okta.com/video/how-fedex-delivers-zero-trust-security-at-scale/)). FedEx uses a bunch of tools that you need access to: Looker for data, Salesforce for a CRM, and Gmail for email. 

If FedEx is using SSO (they are), instead of a username and password for each of those tools, you have **one Okta login** that you use for all of them. When you load the Looker app, it will prompt you to sign in via Okta, and you’ll get redirected to an Okta login screen. If you authenticate with Okta successfully, you’ll get sent back to Looker and can get started. 

This type of flow we just described is called **SP-initiated**, because you started the sign in process from the app you want to log into (Looker, the service provider), not from the identity provider (Okta). But you can also do **IdP-initiated** login: Okta provides a portal of all of the apps you have access to, and you can launch the app from there _already authenticated_ instead.

![Okta flow](<media/14d19fcbcece59a3ece2505293bab32e04b6ca3c-600x298.gif>)

#### 🔍 Deeper Look

The hard engineering work here is integrating your system with Okta and the various other IdPs that your customers are going to want to use (like [OneLogin](https://www.onelogin.com/)). The most popular open source protocol for doing this is called [SAML](http://docs.oasis-open.org/security/saml/Post2.0/sstc-saml-tech-overview-2.0.html) (security assertion markup language), and it’s notoriously frustrating to work with.

SSO is Okta’s bread and butter, but over the years they’ve taken advantage of their position in the ecosystem (a central authority for identity) to build a strong supporting feature set. Like any enterprise-focused website, understanding these features is near impossible. Here are a few broken down:

### 1) Multi factor authentication

You’ve seen enough public breaches to know that username and password alone isn’t particularly secure: authentication through _multiple touch points_ (that security code sent to your phone, or the authenticator app) is getting more and more popular. Okta lets you require this for all of your users, and provides a mobile app (it has 2 stars in the app store!) to generate 2FA codes.

### 2) Directory sync

Large organizations have hundreds of internal user groups with different permission levels – an engineering manager might have admin permissions to databases, while junior engineers can only read from those databases. Okta allows you to build a directory of these users and roles, and sync them with other apps like Github automatically. 

### 3) Lifecycle management

User Lifecycle Management (ULM) is the process of creating and deleting user accounts as people join your organization. Back to our FedEx example, when you join, your IT Admin will need to create accounts for you in Looker, Gmail, and the like – and when you leave, those accounts need to get deactivated so you can’t access company data. Okta provides tooling to do this automatically based on the directory settings you’ve configured.

#### 🔍 Deeper Look

The open source **SCIM** protocol (system for cross-identity management) is the most popular option for building these “directories” of permissions and automating user lifecycles. An example: if an employee leaves your company, you can set up SCIM and Okta to _automatically_ de-provision their accounts.

## Further reading

-   For a more in depth introduction to SSO and SAML, I wrote a beginner’s guide for developers [here](https://workos.com/blog/the-developers-guide-to-sso)
-   Okta covered SCIM in a beginner’s introduction [here](https://www.okta.com/blog/2017/01/what-is-scim/), and you can find the actual spec (for the technically inclined) [here](http://www.simplecloud.info/)
