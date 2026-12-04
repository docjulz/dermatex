<?php
/**
 * Client Stories gallery (server-rendered). Uses the theme's .dx-gallery / .dx-tile markup,
 * so the filter chips and "Load more" in site.js work unchanged.
 *
 * @var array $attributes Block attributes.
 */

defined( 'ABSPATH' ) || exit;

$a    = wp_parse_args( $attributes, array( 'limit' => 24, 'perPage' => 6, 'audience' => '', 'excludeCurrent' => false, 'static' => false ) );
$args = array(
	'post_type'      => 'dx_story',
	'post_status'    => 'publish',
	'posts_per_page' => max( 1, (int) $a['limit'] ),
	'orderby'        => array( 'menu_order' => 'ASC', 'date' => 'DESC' ),
	'meta_query'     => array( array( 'key' => 'dx_release', 'value' => '1' ) ),
);
if ( $a['excludeCurrent'] && is_singular( 'dx_story' ) ) {
	$args['post__not_in'] = array( get_queried_object_id() );
}
if ( $a['audience'] ) {
	$args['tax_query'] = array( array( 'taxonomy' => 'dx_story_audience', 'field' => 'slug', 'terms' => sanitize_title( $a['audience'] ) ) );
}
$q = new WP_Query( $args );
if ( ! $q->have_posts() ) {
	return;
}

$tiles = '';
foreach ( $q->posts as $post ) {
	$s       = dermatex_story( $post->ID );
	$classes = array( 'dx-tile' );
	foreach ( array( 'dx_story_audience', 'dx_story_treatment' ) as $tax ) {
		foreach ( (array) get_the_terms( $post->ID, $tax ) as $t ) {
			if ( $t && ! is_wp_error( $t ) ) {
				$classes[] = 'dx-cat-' . sanitize_html_class( $t->slug );
			}
		}
	}
	$link = $s['has_story'] ? get_permalink( $post ) : '';
	if ( $s['before'] && $s['after'] ) {
		$classes[] = 'dx-tile--compare';
		$media     = '<div class="dx-tile__compare">' . dermatex_story_media( $s ) . '</div>';
	} else {
		$media = dermatex_story_media( $s, $link );
	}
	$name  = esc_html( $s['name'] );
	$title = $link ? '<a href="' . esc_url( $link ) . '">' . $name . '</a>' : $name;
	$body  = '<h3>' . $title . '</h3>';
	if ( $s['condition'] ) {
		$body .= '<p class="dx-note">' . esc_html( $s['condition'] ) . '</p>';
	}
	if ( $s['quote'] ) {
		$body .= '<p class="dx-tile__quote">“' . esc_html( $s['quote'] ) . '”</p>';
	}
	if ( $link ) {
		$body .= '<p><a href="' . esc_url( $link ) . '"><strong>' . sprintf( /* translators: %s: first name */ esc_html__( 'Read %s’s story →', 'dermatex' ), $name ) . '</strong></a></p>';
	}
	$tiles .= '<div id="story-' . esc_attr( $post->post_name ) . '" class="' . esc_attr( implode( ' ', $classes ) ) . '">' . $media . '<div class="dx-tile__body">' . $body . '</div></div>';
}
wp_reset_postdata();

$per      = max( 1, (int) $a['perPage'] );
$gallery  = 'dx-gallery' . ( $a['static'] ? ' dx-gallery--static' : ' dx-per-' . $per );
$wrapper  = get_block_wrapper_attributes( array( 'class' => 'dx-stack dx-gallery-wrap' ) );
?>
<div <?php echo $wrapper; // phpcs:ignore WordPress.Security.EscapeOutput ?>>
	<?php if ( ! $a['static'] ) : ?>
		<p class="dx-gallery-status"><?php esc_html_e( 'Photos shared with client permission.', 'dermatex' ); ?></p>
	<?php endif; ?>
	<div class="<?php echo esc_attr( $gallery ); ?>"><?php echo $tiles; // phpcs:ignore WordPress.Security.EscapeOutput ?></div>
	<?php if ( ! $a['static'] && $q->found_posts > $per ) : ?>
		<div class="wp-block-buttons dx-load-more"><div class="wp-block-button is-style-gold"><a class="wp-block-button__link wp-element-button" href="#stories"><?php esc_html_e( 'Load more stories', 'dermatex' ); ?></a></div></div>
	<?php endif; ?>
</div>
