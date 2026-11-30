# What does Hashicorp do?

Hashicorp sells software that helps developers manage their cloud infrastructure via code-based configuration.

## The TL;DR

Hashicorp sells [open-core](https://technically.dev/posts/whats-open-source) software that **helps developers manage their cloud infrastructure** via code-based configuration and access.

-   [Cloud](https://technically.dev/universe/cloud) infrastructure is **constantly evolving** – larger organizations need to create and modify their resources on the reg 
-   As organizations move towards multi-cloud and infrastructure breadth increases, **managing this stuff is getting more annoying**
-   Hashicorp provides a **suite of open-core tools** like Terraform and Vault to make this process easier for developers
-   The company makes money by **selling packaged solutions to large enterprises** (and a little via cloud)

Hashicorp is a beloved and respected (importantly) brand among developers. And since raising at [a $5B valuation](https://techcrunch.com/2020/03/16/hashicorp-soars-above-5b-valuation-in-new-175m-venture-round/) in March 2020 and going public in December 2021, they've grown to generate $583.1 million in revenue in 2024. \[1\] From Hashicorp's most recent 10-K filing: Our revenue was $583.1 million, $475.9 million, and $320.8 million for the fiscal year ended January 31, 2024, or fiscal 2024, the fiscal year ended January 31, 2023, or fiscal 2023, and the fiscal year ended January 31, 2022, or fiscal 2022, respectively, representing period-over-period growth of 23% and 48%, respectively.

## The core Hashicorp product: simplifying cloud

You can think of Hashicorp as a layer on top of your infrastructure, cloud or otherwise, agnostic to who you’re actually using – Amazon, Google, both of them, on-prem, whatever. And they help developers create and manage that infrastructure in a simple, scale-friendly way. They have products across several categories – cloud, security, networking, and apps – that abstract the lower level details and make it easier for developers to focus on just building their apps.

## Why infrastructure needs managing

To understand Hashicorp, we’ll first need to get a view of what it’s like to manage [cloud infrastructure](https://technically.dev/posts/whats-cloud), especially for larger companies. Let’s put on our x-ray goggles and venture into the desk clump by the wall that gets no light where they put the software engineers.

If you’re running your app(s) on cloud [infrastructure](https://technically.dev/universe/infrastructure) today (and this also applies somewhat to home-grown stuff), your team runs up against **4 major problems**. Well, more than that, but 4 for the purposes of this post.

### 1) Product overload

[AWS has literally hundreds of products](https://technically.dev/posts/aws-for-the-rest-of-us), and it’s not at all uncommon for companies to use 10 or even 20 of them at once. To quote from the original Technically post on AWS:

> _Even medium sized startups will often be using 10+ AWS services from the get go, and more established businesses can easily go past 100. Let’s imagine we’re a startup that sells technical literacy and education software to tech businesses (let’s imagine). We’ve got a basic web application, and a little _[data warehouse](https://technically.dev/universe/data-warehouse)_ for our Growth Lead to report basic company _[metrics](https://technically.dev/universe/metric)_. We might be using:[**EC2**](https://aws.amazon.com/ec2/) to _[deploy](https://technically.dev/universe/deploy)_ our _[web app](https://technically.dev/universe/web-app)_ in a few _[Docker](https://technically.dev/universe/docker)_ containers[**Lambda**](https://aws.amazon.com/lambda/) to process form submissions on the marketing site[**EBS**](https://aws.amazon.com/ebs/) for block storage connected to our EC2 instance(s)[**S3**](https://aws.amazon.com/s3/) to store backups and files for the app and marketing site[**Route53**](https://aws.amazon.com/route53/) to connect our domain name to our AWS _[servers](https://technically.dev/universe/server)_[**RDS**](https://aws.amazon.com/rds/) (Postgres) as our managed _[database](https://technically.dev/universe/database)_ for our web app[**Cloudfront**](https://aws.amazon.com/cloudfront/) as our CDN for serving assets quickly[**VPC**](https://aws.amazon.com/vpc/?nc2=h_ql_prod_fs_vpc) to isolate our resources into a private, secure network[**Backup**](https://aws.amazon.com/backup/?nc2=h_ql_prod_st_bu) to back up our data across services[**Redshift**](https://aws.amazon.com/redshift/?whats-new-cards.sort-by=item.additionalFields.postDateTime&whats-new-cards.sort-order=desc) to store _[analytics](https://technically.dev/universe/analytics)_ data as our _[data warehouse](https://technically.dev/universe/data-warehouse)_These are just the AWS products that you’ll be using - but there are other parts of the ecosystem that help support this product usage; sort of like the glue that keeps things together._

As you might imagine, working with all of these products can get a bit hairy. It’s hard to understand what’s running, what state it’s in, and what you should use for spinning up new apps or services. 

### 2) Configuration hell

Each infrastructure product has different configurations. What region should your EC2 instance be in? What’s the timeout for your Lambda function? What size is your EBS instance? 

These configurations are essential to an efficient infrastructure setup, but creating and maintaining them is understandably complex. It doesn’t help that the AWS console is notoriously difficult to work with. 

### 3) Permissions 

When you’re a small shop with a few developers, it’s OK for everyone to have master access to your infrastructure. But as the team grows, it can get dangerous to be loose with access controls – you’ll want to start giving different developer groups different permission levels. Maybe your platform team has access to adjusting existing configurations, while your application team can only create _new_ instances. 

AWS – and other cloud providers – offer internal IAM (Identity & Access Management) utilities, but they, too, aren’t particularly smooth or easy to use.

### 4) Multi-cloud

The overwhelming majority of cloud-native enterprises are using multiple cloud providers. Now what multi-cloud actually means in practice is beyond the scope of this piece (how diversified do you need to be?), but suffice it to say that large enterprises are using products from multiple cloud providers. That means multiple UIs and CLIs to manage this stuff, multiple billing portals, etc. This is not fun. 

## Hashicorp is a layer on top of your infrastructure

This is where Hashicorp comes in. You can think of them as a layer on top of your infrastructure, cloud or otherwise (like I literally just said in the headline), agnostic to who you’re actually using – Amazon, Google, both of them, on-prem, whatever. And they help developers create and manage that infrastructure in a simple, scale-friendly way. 

#### 🚨 Confusion Alert

“Infrastructure” can mean a lot of different things – a lot of people would call Hashicorp itself part of infrastructure. For the purposes of this post, think of it as anything you’d run an application on: a virtual machine, a [Docker container](https://technically.dev/posts/whats-docker-and-what-are-containers), or any combination of those sorts of things.

We’ll start by running (jogging?) through some high level descriptions of Hashicorp’s core products, and then dive deeper into their most popular one, called Terraform. And unlike AWS, the good people over at Hashicorp seem to be actually able to name their products nicely, which we love. 

![hashicorp cloud platform](<media/b0f741e3da58a52430543a3d339ac4429b65b5aa-2024x698.png>)

#### 😰 Don’t sweat the details

Feel free to skip through this section if it’s too in detail – there’s a lot here. Just keep in mind that Hashicorp’s goal is to be the one-stop-shop for filling in the gaps in your infrastructure – anything that AWS and co. don’t do, plus making them all work together.

### Infrastructure

These products help you manage your infrastructure primitives.

-   [**Terraform**](https://www.hashicorp.com/products/terraform) – create, manage, and destroy infrastructure from any provider with an easy programmatic interface.
-   [**Packer**](https://www.packer.io/) – service for building images that you can place on virtual machines.
-   [**Vagrant**](https://www.vagrantup.com/) – sort of a Docker alternative. Hashicorp’s first product, back in 2010.

### Security

These products help you manage your credentials and access controls.

-   [**Vault**](https://www.hashicorp.com/products/vault) – create and manage access to secrets ([API](https://technically.dev/universe/api) Keys, access tokens, etc).
-   [**Boundary**](https://www.boundaryproject.io/) – system for managing [remote](https://technically.dev/universe/remote) access (like [SSH](https://technically.dev/universe/ssh) Keys or a [VPN](https://technically.dev/universe/vpn)).

### Networking

[**Consul**](https://www.hashicorp.com/products/consul) is a server / service for running your [networking](https://technically.dev/universe/networking) infrastructure – think a centralized registry of all of your different infrastructure, and policies for how they can connect to each other.

### Applications

These products help teams deploy their apps on existing infrastructure setups.

-   [**Nomad**](https://www.hashicorp.com/products/nomad) – sort of a [Kubernetes](https://technically.dev/posts/whats-kubernetes) alternative. Lets you deploy apps on a pool of infrastructure, containerized or otherwise.
-   [**Waypoint**](https://www.waypointproject.io/) – Automates deploying your app on any infrastructure, like [Kubernetes](https://technically.dev/universe/kubernetes) or EC2.

\---

All of the above products are [open source](https://technically.dev/universe/open-source). But Hashicorp does make at least some money, and they do that by packaging a couple of these services into a cloud-based offering, mostly for enterprises (on-prem). The big two are Terraform and Vault, which generated over 88% of their revenue in 2024. \[2\] From Hashicorp's most recent 10-K filing: Terraform and Vault are our most established products with commercial offerings at scale and make up the majority of our revenues, generating collectively over 88% and 85% of our revenues for fiscal 2024 and fiscal 2023, respectively.

Their HashiCorp Cloud Platform (HCP) now offers Terraform, Boundary, Consul, Vault, and Waypoint as fully managed services \[3\] From Hashicorp's most recent 10-K filing: HCP is a common foundation for delivering our products through our fully-managed cloud platform across the public cloud providers. All of our products can be self-managed; our Terraform, Boundary, Consul, Vault, and Waypoint products are available as managed services through HCP. — meaning you don't need to run your own HashiCorp servers. This cloud business is growing, generating $76.1 million in revenue for fiscal 2024 (about 13% of their total revenue).

## Deeper dive: Terraform

To get a better sense of what you’d be doing with these products, let’s dive a bit deeper into Terraform. It’s the piece of Hashicorp that you’ll see discussed most often on the web. Terraform helps you manage infrastructure primitives – things like virtual machines, [Docker](https://technically.dev/universe/docker) containers, [databases](https://technically.dev/posts/whats-a-relational-database), really anything. 

### Why you’d use Terraform

You might use Terraform if:

-   You’re on a platform team and need to build an interface for other engineers at the company to work with your infrastructure securely
-   You want a simpler way to work with the AWS API 
-   You need an easy way to create / manage / destroy infrastructure from multiple providers at the same time

The product is pretty broad, so you’ll find users on smaller and larger teams (and companies) alike.

### Core concepts

You can use Terraform to create, manage, and destroy infrastructure.

-   **Create** – spin up new virtual machines, Docker containers, Kubernetes clusters, etc.
-   **Manage** – change machine sizes, regions, rollover clusters, etc.
-   **Destroy** – you can guess what this one means

Terraform’s secret sauce (or at least some of it) is the concept of [**state**](https://www.terraform.io/docs/language/state/index.html). The product keeps a running log of exactly what your active infrastructure looks like at a given point in time – that helps developers debug and make changes without breaking things. You can even store that state remotely, which is part of why folks pay for Terraform Cloud.

### Quick example

Everything in Terraform starts with a **provider**. You can use Hashicorp official ones, like the AWS provider, but there are hundreds built by the community themselves. Everything is available via their [Registry site](https://registry.terraform.io/).

For our example, the provider we need is AWS. So we’d get started by declaring the provider and resources we’d want to use:

```
terraform {  required_providers {  aws = {    source  = "hashicorp/aws"    version = "~> 2.70"    }  }}
```

Then we might add a resource that we want our fellow developers (or ourselves) at the company to be using:

```
resource "aws_instance" "example" {  ami           = "ami-830c94e3"  instance_type = "t2.micro"}
```

These properties (AMI and Instance Type) are infinitely configurable, and there are hundreds to choose from based on your provider. The power of Terraform is that once you define them here, you can have users spin up new ones based on existing configurations. 

If later on we wanted to update the machine image that this little resource is based on, Terraform gives us a nice change management utility:

```
resource "aws_instance" "example" {ami           = "ami-830c94e3"
```

This is a tiny piece of what you can do – [read more in the docs here](https://www.terraform.io/docs/index.html).
